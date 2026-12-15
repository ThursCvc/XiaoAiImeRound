package com.thurscvc.xiaomiimeround

import android.util.Log
import io.github.libxposed.api.XposedModule
import io.github.libxposed.api.XposedModuleInterface

class ModuleMain : XposedModule() {

    override fun onPackageReady(param: XposedModuleInterface.PackageReadyParam) {
        if (param.packageName != TARGET_PACKAGE) return

        runCatching {
            // The IME's normal keyboard uses a square outline. When this
            // HyperMaterial check is true, it switches to the rounded keyboard
            // container used by the system search box.
            val keyboardHelper = param.classLoader.loadClass(KEYBOARD_HELPER_CLASS)
            val shouldRound = keyboardHelper.getDeclaredMethod("g")

            hook(shouldRound).intercept { true }
            log(Log.INFO, TAG, "rounded keyboard hook installed")
        }.onFailure {
            log(Log.ERROR, TAG, "failed to install rounded keyboard hook", it)
        }
    }

    companion object {
        private const val TAG = "XiaomiImeRound"
        private const val TARGET_PACKAGE = "com.xiaomi.type"
        private const val KEYBOARD_HELPER_CLASS = "hb.n0"
    }
}

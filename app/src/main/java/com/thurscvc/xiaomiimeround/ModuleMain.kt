package com.thurscvc.xiaomiimeround

import android.util.Log
import io.github.libxposed.api.XposedModule
import io.github.libxposed.api.XposedModuleInterface

class ModuleMain : XposedModule() {

    override fun onPackageReady(param: XposedModuleInterface.PackageReadyParam) {
        if (param.packageName != TARGET_PACKAGE) return

        var installed = 0
        for (className in KEYBOARD_HELPER_CLASSES) {
            val shouldRound = try {
                val keyboardHelper = param.classLoader.loadClass(className)
                keyboardHelper.getDeclaredMethod("g")
            } catch (_: Throwable) {
                // The helper is obfuscated differently between IME versions.
                // A missing candidate is expected for the other versions.
                continue
            }

            runCatching {
                // The IME's normal keyboard uses a square outline. When this
                // HyperMaterial check is true, it switches to the rounded
                // keyboard container used by the system search box.
                hook(shouldRound).intercept { true }
                installed++
                log(Log.INFO, TAG, "rounded keyboard hook installed: $className")
            }.onFailure {
                log(Log.ERROR, TAG, "failed to hook $className", it)
            }
        }

        if (installed == 0) {
            log(Log.ERROR, TAG, "no supported keyboard helper class found")
        }
    }

    companion object {
        private const val TAG = "XiaomiImeRound"
        private const val TARGET_PACKAGE = "com.xiaomi.type"
        private val KEYBOARD_HELPER_CLASSES = listOf("hb.n0", "b62")
    }
}

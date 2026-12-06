#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2024 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/oneplus/sm6375-common',
    'hardware/oplus',
    'hardware/qcom-caf/sm8350',
    'hardware/qcom-caf/wlan',
    'vendor/qcom/opensource/commonsys-intf/display',
    'vendor/qcom/opensource/commonsys/display',
    'vendor/qcom/opensource/dataservices',
]


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_vendor' if partition in ['odm', 'vendor'] else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    (
        'com.qualcomm.qti.dpm.api@1.0',
        'libmmosal',
        'vendor.qti.diaghal@1.0',
        'vendor.qti.hardware.wifidisplaysession@1.0',
        'vendor.qti.imsrtpservice@3.0',
        'vendor.qti.imsrtpservice@3.1',
        'vendor.qti.ImsRtpService-V1-ndk',
        'vendor.qti.hardware.dpmaidlservice-V1-ndk',
        'vendor.qti.hardware.dpmservice@1.0',
        # stock composer stack, see the Display (composer stack) section
        'android.hardware.graphics.composer3-V2-ndk',
        'libcolor-default',
        'libdisplayconfig.qti',
        'libdisplaydebug',
        'libdisplayskuutils',
        'libdpp_manager',
        'libdrmutils',
        'libhdr_stub',
        'libhistogram',
        'libqdcm-algo',
        'libqdcm-json-mode-parser',
        'libqdutils',
        'libqservice',
        'libsdedrm',
        'libsdmcore',
        'libsdmdal',
        'libsdmextension',
        'libsdmutils',
        'vendor.display.color@1.0',
        'vendor.display.color@1.1',
        'vendor.display.color@1.2',
        'vendor.display.color@1.3',
        'vendor.display.color@1.4',
        'vendor.display.color@1.5',
        'vendor.display.config@1.0',
        'vendor.display.config@1.1',
        'vendor.display.config@1.10',
        'vendor.display.config@1.11',
        'vendor.display.config@1.2',
        'vendor.display.config@1.3',
        'vendor.display.config@1.4',
        'vendor.display.config@1.5',
        'vendor.display.config@1.6',
        'vendor.display.config@1.7',
        'vendor.display.config@1.8',
        'vendor.display.config@1.9',
        'vendor.display.config@2.0',
        'vendor.display.postproc@1.0',
        'vendor.qti.hardware.display.color-V1-ndk',
        'vendor.qti.hardware.display.composer3-V1-ndk',
        'vendor.qti.hardware.display.composer@1.0',
        'vendor.qti.hardware.display.composer@2.0',
        'vendor.qti.hardware.display.config-V1-ndk',
        'vendor.qti.hardware.display.config-V10-ndk',
        'vendor.qti.hardware.display.config-V2-ndk',
        'vendor.qti.hardware.display.config-V3-ndk',
        'vendor.qti.hardware.display.config-V4-ndk',
        'vendor.qti.hardware.display.config-V5-ndk',
        'vendor.qti.hardware.display.config-V6-ndk',
        'vendor.qti.hardware.display.config-V7-ndk',
        'vendor.qti.hardware.display.config-V8-ndk',
        'vendor.qti.hardware.display.config-V9-ndk',
        'vendor.qti.hardware.display.demura-V1-ndk',
        'vendor.qti.hardware.display.postproc-V1-ndk',
    ): lib_fixup_vendor_suffix,
}

blob_fixups: blob_fixups_user_type = {
    'odm/etc/gps.conf': blob_fixup()
        .binary_regex_replace(b'com.oplus.locationproxy', b'com.google.android.carrierlocation')
        .binary_regex_replace(b'DEBUG_LEVEL = 3', b'DEBUG_LEVEL = 2'),
    'odm/etc/izat.conf': blob_fixup()
        .regex_replace(r'(PROCESS_NAME=lowi-server\nPROCESS_ARGUMENT=\nPROCESS_STATE=)DISABLED', r'\1ENABLED'),
    'odm/etc/init/init.network.rc': blob_fixup()
        .binary_regex_replace(rb'/\* Huo\.Chen[^\n]*\*/\r?\n', b''),
    'vendor/etc/init/vendor.qti.diag.rc': blob_fixup()
        .binary_regex_replace(rb'ifdef OPLUS_FEATURE_DEVICE_LOG\r?\n', b''),
    ('odm/lib64/mediadrm/libwvdrmengine.so', 'odm/lib64/libwvhidl.so'): blob_fixup()
        .add_needed('libcrypto_shim.so'),
    'product/app/PowerOffAlarm/PowerOffAlarm.apk': blob_fixup()
        .apktool_patch('blob-patches/PowerOffAlarm.patch'),
    'product/etc/sysconfig/com.android.hotwordenrollment.common.util.xml': blob_fixup()
        .regex_replace('/my_product', '/product'),
    'system/framework/WfdCommon.jar': blob_fixup()
        .apktool_patch('blob-patches/WfdCommon.patch'),
    'system_ext/lib64/libwfdservice.so': blob_fixup()
        .replace_needed('android.media.audio.common.types-V4-cpp.so', 'android.media.audio.common.types-V5-cpp.so'),
    # ro.board.platform stays "holi", but SoC 507 needs the blair codec variant
    'vendor/bin/init.qti.media.sh': blob_fixup()
        .regex_replace(r'"blair"\)', '"blair"|"holi")'),
    ('vendor/etc/media_codecs_blair.xml', 'vendor/etc/media_codecs_holi.xml'): blob_fixup()
        .regex_replace(r'( *)<Include href="media_codecs_google_audio.xml" />',
                       r'\1<Include href="media_codecs_dolby_audio.xml" />\n\1<Include href="media_codecs_google_audio.xml" />'),
    'vendor/etc/seccomp_policy/codec2.vendor.ext-arm64.policy': blob_fixup()
        .add_line_if_missing('getppid: 1')
        .add_line_if_missing('uname: 1'),
    'vendor/lib64/libqcodec2_core.so': blob_fixup()
        .add_needed('libcodec2_shim.so'),
    ('vendor/etc/media_blair/video_system_specs.json'): blob_fixup()
        .regex_replace('"max_retry_alloc_output_timeout": 10000,', '"max_retry_alloc_output_timeout": 0,'),
    'vendor/etc/msm_irqbalance.conf': blob_fixup()
        .regex_replace('IGNORED_IRQ=19,21,38$', 'IGNORED_IRQ=19,21,38,209,218'),
    'vendor/etc/init/vendor.qti.hardware.display.composer-service.rc': blob_fixup()
        .regex_replace(r'    #[^\n]*\n    writepid /dev/cpuset/display/tasks', '    task_profiles ServiceCapacityLow'),
    (
        'vendor/bin/hw/vendor.qti.hardware.display.composer-service',
        'vendor/lib/libdpps.so',
        'vendor/lib/libsnapdragoncolor-manager.so',
        'vendor/lib64/libdpps.so',
        'vendor/lib64/libsnapdragoncolor-manager.so',
    ): blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    (
        'vendor/bin/xtra-daemon',
        'vendor/lib64/libcne.so',
        'vendor/lib64/libqcc_sdk.so',
        'vendor/lib64/libqms_client.so',
    ): blob_fixup()
        .add_needed('libbinder_shim.so'),
    'vendor/lib64/vendor.libdpmframework.so': blob_fixup()
        .add_needed('libbinder_shim.so')
        .add_needed('libhidlbase_shim.so'),
    (
        'vendor/etc/qcril_database/upgrade/config/0010.0_config.sql',
        'vendor/etc/qcril_database/upgrade/config/0011.0_config.sql',
    ): blob_fixup()
        .regex_replace('def_val="1" WHERE property="persist.vendor.radio.poweron_opt"', 'def_val="0" WHERE property="persist.vendor.radio.poweron_opt"'),
}  # fmt: skip

module = ExtractUtilsModule(
    'sm6375-common',
    'oneplus',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()

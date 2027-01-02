---
title: "rocm-test-launcher(1)"
name: "rocm-test-launcher"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rocm-test-launcher/"
description: "rocm-test-launcher – rocm-test-launcher"
---

<p>rocm-test-launcher – rocm-test-launcher</p> <h2>DESCRIPTION</h2>
<p>usage: rocm-test-launcher [options] CMD [ARGS ...]</p>
<p>Checks for availability of and access to an AMD GPU, runs the test, and exits with the exit code of the test, or with exit code 77 (&quot;skipped&quot;) if no (accessible) GPU was found. Optionally exports some system data as autopkgtest artifacts.</p>
<p>Use this helper to skip tests on ci.debian.net (which doesn't support GPUs) but have them run on ci.rocm.debian.net (which supports multiple AMD GPU architectures). The latter automatically tests all packages in the official Archive that depend on any package from the Debian ROCm Team.</p>
<p>To run the autopkgtests on your own system, in a QEMU VM or a rootless podman container, you will need the utilities provided by package rocm-qemu-support resp. rocm-podman-support.</p> <h3>Supported options:</h3>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print this help</dd>
</dl>
<p><b>--cd-tmp</b></p>
<dl> 
 
<dd>Change directory to AUTOPKGTEST_TMP before executing the test.</dd>
</dl> <h3>Supported environment variables:</h3>
<dl> 
 
<dd>ROCM_TEST_LAUNCHER_WITH_DMESG</dd> 
 
<dd>If set, export dmesg before and after the test as an autopkgtest artifact. The user in the testbed must have access to dmesg, so either the user needs to be privileged, or dmesg must not be restricted. Restriction can be lifted with sudo `sysctl kernel.dmesg_restrict=0`.</dd> 
 
<dd>ROCM_TEST_LAUNCHER_WITH_DRI[=PATH]</dd> 
 
<dd>If set, export firmware and possibly other GPU-specific information as an autopkgtest artifact. The user in the testbed must have access to &quot;/sys/kernel/debug/dri/&quot;, which requires privileges. Alternatively, one can bind-mount that directory to some user-readable path, eg: `mount <b>--bind</b> <i>/sys/kernel/debug/dri</i> /tmp/foo`, and pass that path as ROCM_TEST_LAUNCHER_WITH_DRI=/tmp/foo.</dd> 
 
<dd>ROCM_TEST_LAUNCHER_WITH_ROCMINFO</dd> 
 
<dd>If set, export the output of `rocminfo` as an autopkgtest artifact.</dd>
</dl> <h3>Examples for d/tests/control:</h3>
<dl> 
 
<dd>Simple:</dd> 
 
<dd>Test-Command: rocm-autopkgtest-helper <b>--verbose</b> <b>--skip</b> BadTest123 Depends: @, rocm-autopkgtest-helper Restrictions: skippable Architecture: amd64 arm64 ppc64el</dd> 
 
<dd>Write your own test runner/wrapper, have rocm-autopkgtest-helper call it:</dd> 
 
<dd>Test-Command: rocm-autopkgtest-helper debian/tests/my-runner Depends: @, rocm-autopkgtest-helper Restrictions: skippable Architecture: amd64 arm64 ppc64el</dd>
</dl>

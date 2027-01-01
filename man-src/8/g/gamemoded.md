---
title: "gamemoded(8)"
name: "gamemoded"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gamemoded/"
description: "gamemoded – daemon that optimises system performance on demand"
---

<p>gamemoded – daemon that optimises system performance on demand</p> <h2>SYNOPSIS</h2>
<pre><code>gamemoded [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>GameMode</b> is a daemon/lib combo for Linux that allows games to request a set of optimisations be temporarily applied to the host OS.</p>
<p>The design has a clear cut abstraction between the host daemon and library (<b>gamemoded</b> and <b>libgamemode</b>), and the client loaders (<b>libgamemodeauto</b> and <b>gamemode_client.h</b>) that allows for safe usage without worrying about whether the daemon is installed or running. This design also means that while the host library currently relies on systemd for exchanging messages with the daemon, it's entirely possible to implement other internals that still work with the same clients.</p>
<p><b>GameMode</b> was designed primarily as a stop-gap solution to problems with the Intel and AMD CPU powersave or ondemand governors, but is intended to be expanded beyond just CPU governor states, as there are a wealth of automation tasks one might want to apply.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r[PID], --request=[PID]</b></dt> 
<dd>Toggle gamemode for process. When no PID given, requests gamemode and pauses</dd> 
<dt><b>-s[PID], --status=[PID]</b></dt> 
<dd>Query the status of gamemode for process When no PID given, queries the status globally</dd> 
<dt><b>-d, --daemonize</b></dt> 
<dd>Run the daemon as a separate process (daemonize it)</dd> 
<dt><b>-l, --log-to-syslog</b></dt> 
<dd>Log to syslog</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help text</dd> 
<dt><b>-t, --test</b></dt> 
<dd>Run diagnostic tests on the current installation</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the version  </dd>
</dl> <h2>USAGE</h2>
<p><b>libgamemodeauto.so.0</b> can be pre-loaded into any program to request <b>gamemoded</b> begin or end the mode. See <a href="/docs/linux/man/1-gamemoderun/">gamemoderun</a>(1) for details.</p>
<p>The <b>gamemode_client.h</b> header can be used by developers to build the requests into a program:</p>
 <pre>#include &quot;gamemode_client.h&quot;
    if( gamemode_request_start() &lt; 0 ) {
        fprintf( stderr, &quot;gamemode request failed: %s\n&quot;, gamemode_error_string() )
    }
    /* run the process */
    /* Not required, gamemoded can clean up after game exits */
    gamemode_request_end();</pre> <p>Atlernatively developers can define <b>GAMEMODE_AUTO</b> to mimic the behaviour of <b>libgamemodeauto.so.0</b>:</p>
 <pre>#define GAMEMODE_AUTO
#include &quot;gamemode_client.h&quot;</pre> <p>Or, distribute <b>libgamemodeauto.so.0</b> and either link with <b>-lgamemodeauto</b> or inject it as above with <b>LD_PRELOAD</b>.</p>
 <h2>CONFIG</h2>
<p><b>gamemoded</b> will load and merge <b>gamemode.ini</b> config files from these directories in the following order:</p>

<p>/usr/share/gamemode/</p>
<p>/etc/</p>
<p>$XDG_CONFIG_HOME or $HOME/.config/</p>
<p>$PWD</p>
<p>Behaviour of the config file can be explained by presenting a commented example:</p>
 <pre>[general]
; The reaper thread will check every 5 seconds for exited clients, for config file changes, and for the CPU/iGPU power balance
reaper_freq=5
; The desired governor is used when entering GameMode instead of &quot;performance&quot;
desiredgov=performance
; The default governor is used when leaving GameMode instead of restoring the original value
;defaultgov=powersave
; The iGPU desired governor is used when the integrated GPU is under heavy load
igpu_desiredgov=powersave
; Threshold to use to decide when the integrated GPU is under heavy load.
; This is a ratio of iGPU Watts / CPU Watts which is used to determine when the
; integraged GPU is under heavy enough load to justify switching to
; igpu_desiredgov.  Set this to -1 to disable all iGPU checking and always
; use desiredgov for games.
igpu_power_threshold=0.3
; GameMode can change the scheduler policy to SCHED_ISO on kernels which support it (currently
; not supported by upstream kernels). Can be set to &quot;auto&quot;, &quot;on&quot; or &quot;off&quot;. &quot;auto&quot; will enable
; with 4 or more CPU cores. &quot;on&quot; will always enable. Defaults to &quot;off&quot;.
softrealtime=off
; GameMode can renice game processes. You can put any value between 0 and 20 here, the value
; will be negated and applied as a nice value (0 means no change). Defaults to 0.
; To use this feature, the user must be added to the gamemode group (and then rebooted):
; sudo usermod -aG gamemode $(whoami)
renice=0
; By default, GameMode adjusts the iopriority of clients to BE/0, you can put any value
; between 0 and 7 here (with 0 being highest priority), or one of the special values
; &quot;off&quot; (to disable) or &quot;reset&quot; (to restore Linux default behavior based on CPU priority),
; currently, only the best-effort class is supported thus you cannot set it here
ioprio=0
; Sets whether gamemode will inhibit the screensaver when active
; Defaults to 1
inhibit_screensaver=1
; Sets whether gamemode will disable split lock mitigation when active
; Defaults to 1
disable_splitlock=1
[filter]
; If &quot;whitelist&quot; entry has a value(s)
; gamemode will reject anything not in the whitelist
;whitelist=RiseOfTheTombRaider
; Gamemode will always reject anything in the blacklist
;blacklist=HalfLife3
;    glxgears
[gpu]
; Here Be Dragons!
; Warning: Use these settings at your own risk
; Any damage to hardware incurred due to this feature is your responsibility and yours alone
; It is also highly recommended you try these settings out first manually to find the sweet spots
; Setting this to the keyphrase &quot;accept-responsibility&quot; will allow gamemode to apply GPU optimisations such as overclocks
;apply_gpu_optimisations=0
; The DRM device number on the system (usually 0), ie. the number in /sys/class/drm/card0/
;gpu_device=0
; Nvidia specific settings
; Requires the coolbits extension activated in nvidia-xconfig
; This corresponds to the desired GPUPowerMizerMode
; &quot;Adaptive&quot;=0 &quot;Prefer Maximum Performance&quot;=1 and &quot;Auto&quot;=2
; See NV_CTRL_GPU_POWER_MIZER_MODE and friends in https://github.com/NVIDIA/nvidia-settings/blob/master/src/libXNVCtrl/NVCtrl.h
;nv_powermizer_mode=1
; These will modify the core and mem clocks of the highest perf state in the Nvidia PowerMizer
; They are measured as Mhz offsets from the baseline, 0 will reset values to default, -1 or unset will not modify values
;nv_core_clock_mhz_offset=0
;nv_mem_clock_mhz_offset=0
; AMD specific settings
; Requires a relatively up to date AMDGPU kernel module
; See: https://dri.freedesktop.org/docs/drm/gpu/amdgpu.html#gpu-power-thermal-controls-and-monitoring
; It is also highly recommended you use lm-sensors (or other available tools) to verify card temperatures
; This corresponds to power_dpm_force_performance_level, &quot;manual&quot; is not supported for now
;amd_performance_level=high
[cpu]
; Parking or Pinning can be enabled with either &quot;yes&quot;, &quot;true&quot; or &quot;1&quot; and disabled with &quot;no&quot;, &quot;false&quot; or &quot;0&quot;.
; Either can also be set to a specific list of cores to park or pin, comma separated list where &quot;-&quot; denotes
; a range. E.g &quot;park_cores=1,8-15&quot; would park cores 1 and 8 to 15.
; The default is uncommented is to disable parking but enable pinning. If either is enabled the code will
; currently only properly autodetect Ryzen 7900x3d, 7950x3d and Intel CPU:s with E- and P-cores.
; For Core Parking, user must be added to the gamemode group (not required for Core Pinning):
; sudo usermod -aG gamemode $(whoami)
;park_cores=no
;pin_cores=yes
[supervisor]
; This section controls the new gamemode functions gamemode_request_start_for and gamemode_request_end_for
; The whilelist and blacklist control which supervisor programs are allowed to make the above requests
;supervisor_whitelist=
;supervisor_blacklist=
; In case you want to allow a supervisor to take full control of gamemode, this option can be set
; This will only allow gamemode clients to be registered by using the above functions by a supervisor client
;require_supervisor=0
[custom]
; Custom scripts (executed using the shell) when gamemode starts and ends
;start=notify-send &quot;GameMode started&quot;
;    /home/me/bin/stop_foldingathome.sh
;end=notify-send &quot;GameMode ended&quot;
;    /home/me/bin/start_foldingathome.sh
; Timeout for scripts (seconds). Scripts will be killed if they do not complete within this time.
;script_timeout=10</pre>  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gamemoderun/">gamemoderun</a>(1), <a href="/docs/linux/man/1-systemd/">systemd</a>(1)</p>
 <h2>ABOUT</h2>
<p>GameMode source can be found at <i>https://github.com/FeralInteractive/gamemode.git</i></p>
 <h2>AUTHOR</h2>
<p>Feral Interactive (linux-contact@feralinteractive.com)</p>

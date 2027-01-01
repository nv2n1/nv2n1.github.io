---

title: "nvidia-persistenced(1)"
name: "nvidia-persistenced"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvidia-persistenced/"
description: "nvidia-persistenced – A daemon to maintain persistent software state in the NVIDIA driver."
---

<p>nvidia-persistenced – A daemon to maintain persistent software state in the NVIDIA driver.</p>
 <h2>SYNOPSIS</h2>
<pre><code>nvidia-persistenced</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nvidia-persistenced</b> utility is used to enable persistent software state in the NVIDIA driver. When persistence mode is enabled, the daemon prevents the driver from releasing device state when the device is not in use. This can improve the startup time of new clients in this scenario.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Print the utility version and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information for the command line options and exit.</dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>Controls how much information is printed. By default, nvidia-persistenced will only print errors and warnings to syslog for unexpected events, as well as startup and shutdown notices. Specifying this flag will cause nvidia-persistenced to also print notices to syslog on state transitions, such as when persistence mode is enabled or disabled, and informational messages on startup and exit.</dd> 
<dt><b>-u </b><i>USERNAME</i><b>, --user=</b><i>USERNAME</i></dt> 
<dd>Runs nvidia-persistenced with the user permissions of the user specified by the <i>USERNAME</i> argument. This user must have write access to the /var/run/nvidia-persistenced directory. If this directory does not exist, nvidia-persistenced will attempt to create it prior to changing the process user and group IDs. If this option is not given, nvidia-persistenced will not attempt to change the process user ID.</dd> 
<dt><b>-g </b><i>GROUPNAME</i><b>, --group=</b><i>GROUPNAME</i></dt> 
<dd>Runs nvidia-persistenced with the group permissions of the group specified by the <i>GROUPNAME</i> argument. If both this option and the --user option are given, this option will take precedence when determining the group ID to use. If this option is not given, nvidia-persistenced will use the primary group ID of the user specified by the --user option argument. If the --user option is also not given, nvidia-persistenced will not attempt to change the process group ID.</dd> 
<dt><b>--persistence-mode, --no-persistence-mode</b></dt> 
<dd>By default, nvidia-persistenced starts with persistence mode enabled for all devices. Use '--no-persistence-mode' to force persistence mode off for all devices on startup.</dd> 
<dt><b>--uvm-persistence-mode, --no-uvm-persistence-mode</b></dt> 
<dd>By default, nvidia-persistenced starts with UVM persistence mode disabled for all devices. Use '--uvm-persistence-mode' to force UVM persistence mode for supported devices on startup. When UVM persistence mode is enabled, a GPU cannot enter the PCI-Express Runtime D3 low-power state. Refer to the NVIDIA Accelerated Linux Graphics Driver README chapter on PCI-Express Runtime D3 (RTD3) Power Management. Enabling UVM persistence mode may result in additional GPU memory usage being reported, even when no applications are running.</dd> 
<dt><b>--nvidia-cfg-path=</b><i>PATH</i></dt> 
<dd>The nvidia-cfg library is used to communicate with the NVIDIA kernel module to query and manage GPUs in the system. This library is required by nvidia-persistenced. This option tells nvidia-persistenced where to look for this library (in case it cannot find it on its own). This option should normally not be needed.  </dd>
</dl> <h2>INSTALLATION</h2>
<p>When installed by <b>nvidia-installer</b> , sample init scripts to start the daemon for some of the more prevalent init systems are installed as the compressed tarball /usr/share/doc/NVIDIA_GLX-1.0/sample/nvidia-persistenced-init.tar.bz2. These init scripts should be customized to the user's distribution and installed in the proper location by the user to run <b>nvidia-persistenced</b> on system initialization.</p>
<p>Once the init script is installed so that the daemon is running, users should not normally need to manually interact with <b>nvidia-persistenced:</b> the NVIDIA management utilities, such as <b>nvidia-smi,</b> can communicate with it automatically as necessary to manage persistence mode.</p>
<p>See the &quot;Using the nvidia-persistenced Utility&quot; section of the NVIDIA Linux Graphics Driver README for more background, information about installing the <b>nvidia-persistenced</b> utility to run on system initialization, and troubleshooting tips.</p> <h2>PRIVILEGES</h2>
<p>The daemon does not require root privileges to run, and may safely be run as an unprivileged user, given that its runtime directory, /var/run/nvidia-persistenced, is created for and owned by that user prior to starting the daemon. <b>nvidia-persistenced</b> also requires read and write access to the NVIDIA character device files. If the permissions of the device files have been altered through any of the NVreg_DeviceFileUID, NVreg_DeviceFile_GID, or NVreg_DeviceFileMode NVIDIA kernel module options, <b>nvidia-persistenced</b> will need to run as a suitable user.</p>
<p>If the daemon is started with root privileges, the <b>--user</b> option may be used instead to indicate that the daemon should drop its privileges and run as the specified user after setting up its runtime directory. Using this option may cause the daemon to be unable to remove the /var/run/nvidia-persistenced directory when it is killed, if the specified user does not have write permissions to /var/run. In this case, directory removal should be handled by a post-execution script. See the sample init scripts provided in /usr/share/doc/NVIDIA_GLX-1.0/sample/nvidia-persistenced-init.tar.bz2 for examples of this behavior.</p>
<p>The daemon indirectly utilizes <b>nvidia-modprobe</b> via the nvidia-cfg library to load the NVIDIA kernel module and create the NVIDIA character device files after the daemon has dropped its root privileges, if it had any to begin with. If <b>nvidia-modprobe</b> is not installed, the daemon may not be able to start properly if it is not run with root privileges.</p> <h2>OTHER</h2>
<p>The source code to <b>nvidia-persistenced</b> is available here: <br/> ⟨ https://download.nvidia.com/XFree86/nvidia-persistenced/ ⟩</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>nvidia-persistenced</b></dt> 
<dd>Starts the NVIDIA Persistence Daemon with persistence mode enabled for all NVIDIA devices.</dd> 
<dt><b>nvidia-persistenced --no-persistence-mode</b></dt> 
<dd>Starts the NVIDIA Persistence Daemon with persistence mode disabled for all NVIDIA devices.</dd> 
<dt><b>nvidia-persistenced --user=foo</b></dt> 
<dd>Starts the NVIDIA Persistence Daemon so that it will run as user 'foo'.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Will Davis <br/> NVIDIA Corporation</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nvidia-smi/">nvidia-smi</a></b>(1), <b>nvidia-modprobe</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2016 NVIDIA Corporation.</p>

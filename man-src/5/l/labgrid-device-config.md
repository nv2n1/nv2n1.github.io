---
title: "labgrid-device-config(5)"
name: "labgrid-device-config"
section: "5"
letter: "l"
url: "/docs/linux/man/5-labgrid-device-config/"
description: "labgrid-device-config – test configuration files"
---

<p>labgrid-device-config – test configuration files</p> <h2>LABGRID TEST CONFIGURATION FILES</h2> <h3>SYNOPSIS</h3>
<p><b>*.yaml</b></p> <h3>DESCRIPTION</h3>
<p>To integrate a device into a labgrid test, labgrid needs to have a description of the device and how to access it.</p>
<p>This manual page is divided into section, each describing one top-level yaml key.</p> <h3>TARGETS</h3>
<p>The <b>targets:</b> top key configures a <b>target</b>, it's <b>drivers</b> and <b>resources</b>.</p>
<p>The top level key is the name of the target, it needs both a <b>resources</b> and <b>drivers</b> subkey. The order of instantiated <b>resources</b> and <b>drivers</b> is important, since they are parsed as an ordered dictionary and may depend on a previous driver.</p>
<p>For a list of available resources and drivers refer to <i>https://labgrid.readthedocs.io/en/latest/configuration.html</i>.</p> <h3>OPTIONS</h3>
<p>The <b>options:</b> top key configures various options such as the coordinator_address.</p> <h3>OPTIONS KEYS</h3> <dl> 
<dt><b><b>coordinator_address</b></b></dt> 
<dd>takes as parameter the coordinator <b>HOST[:PORT]</b> to connect to. Defaults to <b>127.0.0.1:20408</b>.</dd>
</dl><h3>IMAGES</h3>
<p>The <b>images:</b> top key provides paths to access preconfigured images to flash onto the board. The image paths can be either relative to the YAML file or absolute.</p> <h3>IMAGE KEYS</h3>
<p>The subkeys consist of image names as keys and their paths as values. The corresponding name can than be used with the appropriate tool found under TOOLS.</p> <h3>IMAGE EXAMPLE</h3>
<p>Two configured images, one for the root filesystem, one for the bootloader:</p> 
<pre>images:
  root: &quot;platform-v7a/images/root.img&quot;
  boot: &quot;platform-v7a/images/barebox.img&quot;
</pre>
<h3>TOOLS</h3>
<p>The <b>tools:</b> top key provides paths to binaries such as fastboot.</p> <h3>TOOLS KEYS</h3> <dl> 
<dt><b><b>dfu-util</b></b></dt> 
<dd>Path to the dfu-util binary, used by the DFUDriver. See: <i>https://dfu-util.sourceforge.net/</i></dd> 
<dt><b><b>dpcmd</b></b></dt> 
<dd>Path to the dpcmd binary, used by the DediprogFlashDriver. See: <i>https://github.com/DediProgSW/SF100Linux</i></dd> 
<dt><b><b>fastboot</b></b></dt> 
<dd>Path to the fastboot binary, used by the AndroidFastbootDriver. See: <i>https://developer.android.com/studio/releases/platform-tools</i></dd> 
<dt><b><b>flashrom</b></b></dt> 
<dd>Path to the flashrom binary, used by the FlashromDriver. See: <i>https://www.flashrom.org/</i></dd> 
<dt><b><b>imx_usb</b></b></dt> 
<dd>Path to the imx_usb binary, used by the BDIMXUSBDriver. See: <i>https://github.com/boundarydevices/imx_usb_loader</i></dd> 
<dt><b><b>imx-usb-loader</b></b></dt> 
<dd>Path to the imx-usb-loader binary, used by the IMXUSBDriver. See: <i>https://git.pengutronix.de/cgit/barebox/tree/scripts/imx/imx-usb-loader.c</i></dd> 
<dt><b><b>jtagconfig</b></b></dt> 
<dd>Path to the jtagconfig binary, used by the QuartusHPSDriver. See: <i>https://www.intel.com/content/www/us/en/docs/programmable/683689/current/jtagconfig.html</i></dd> 
<dt><b><b>mxs-usb-loader</b></b></dt> 
<dd>Path to the mxs-usb-loader binary, used by the MXSUSBDriver. See: <i>https://git.pengutronix.de/cgit/barebox/tree/scripts/mxs-usb-loader.c?h=v2017.03.0</i></dd> 
<dt><b><b>openocd</b></b></dt> 
<dd>Path to the openocd binary, used by the OpenOCDDriver. See: <i>https://openocd.org/</i></dd> 
<dt><b><b>quartus_hps</b></b></dt> 
<dd>Path to the quartus_hps binary, used by the QuartusHPSDriver. See: <i>https://www.intel.com/content/www/us/en/docs/programmable/683039/22-3/hps-flash-programmer.html</i></dd> 
<dt><b><b>rk-usb-loader</b></b></dt> 
<dd>Path to the rk-usb-loader binary, used by the RKUSBDriver. See: <i>https://git.pengutronix.de/cgit/barebox/tree/scripts/rk-usb-loader.c</i></dd> 
<dt><b><b>rsync</b></b></dt> 
<dd>Path to the rsync binary, used by the SSHDriver. See: <i>https://github.com/rsyncproject/rsync</i></dd> 
<dt><b><b>scp</b></b></dt> 
<dd>Path to the scp binary, used by the SSHDriver. See: <i>https://github.com/openssh/openssh-portable</i></dd> 
<dt><b><b>sd-mux-ctrl</b></b></dt> 
<dd>Path to the sd-mux-ctrl binary, used by the USBSDWireDriver. See: <i>https://git.tizen.org/cgit/tools/testlab/sd-mux/</i></dd> 
<dt><b><b>sispmctl</b></b></dt> 
<dd>Path to the sispmctl binary, used by the SiSPMPowerDriver. See: <i>https://sispmctl.sourceforge.net/</i></dd> 
<dt><b><b>ssh</b></b></dt> 
<dd>Path to the ssh binary, used by the SSHDriver. See: <i>https://github.com/openssh/openssh-portable</i></dd> 
<dt><b><b>sshfs</b></b></dt> 
<dd>Path to the sshfs binary, used by the SSHDriver. See: <i>https://github.com/libfuse/sshfs</i></dd> 
<dt><b><b>uhubctl</b></b></dt> 
<dd>Path to the uhubctl binary, used by the USBPowerDriver. See: <i>https://github.com/mvp/uhubctl</i></dd> 
<dt><b><b>usbmuxctl</b></b></dt> 
<dd>Path to the usbmuxctl tool, used by the LXAUSBMuxDriver. <i>https://github.com/linux-automation/usbmuxctl</i></dd> 
<dt><b><b>usbsdmux</b></b></dt> 
<dd>Path to the usbsdmux tool, used by the USBSDMuxDriver. See: <i>https://github.com/linux-automation/usbsdmux</i></dd> 
<dt><b><b>uuu-loader</b></b></dt> 
<dd>Path to the uuu-loader binary, used by the UUUDriver. See: <i>https://github.com/nxp-imx/mfgtools</i></dd> 
<dt><b><b>ykushcmd</b></b></dt> 
<dd>Path to the ykushcmd binary, used by the YKUSHPowerDriver. See: <i>https://github.com/Yepkit/ykush</i></dd>
</dl><p>The QEMUDriver expects a custom key set via its <b>qemu_bin</b> argument. See <i>https://www.qemu.org/</i></p> <h3>TOOLS EXAMPLE</h3>
<p>Configure the tool path for <b>imx-usb-loader</b>:</p> 
<pre>tools:
  imx-usb-loader: &quot;/opt/labgrid-helper/imx-usb-loader&quot;
</pre>
<h3>IMPORTS</h3>
<p>The <b>imports</b> key is a list of files or python modules which are imported by the environment after loading the configuration. Paths relative to the configuration file are also supported. This is useful to load drivers and strategy which are contained in your testsuite, since the import is done before instantiating the targets.</p> <h3>IMPORTS EXAMPLE</h3>
<p>Import a local <b>myfunctions.py</b> file:</p> 
<pre>imports:
  - myfunctions.py
</pre>
<h3>EXAMPLES</h3>
<p>A sample configuration with one <b>main</b> target, accessible via SerialPort <b>/dev/ttyUSB0</b>, allowing usage of the ShellDriver:</p> 
<pre>targets:
  main:
    resources:
      RawSerialPort:
        port: &quot;/dev/ttyUSB0&quot;
    drivers:
      SerialDriver: {}
      ShellDriver:
        prompt: 'root@[\w-]+:[^ ]+ '
        login_prompt: ' login: '
        username: 'root'
</pre>
<p>A sample configuration with <b>RemotePlace</b>, using the tools configuration and importing the local <b>mystrategy.py</b> file. The <b>MyStrategy</b> strategy is contained in the loaded local python file:</p> 
<pre>targets:
  main:
    resources:
      RemotePlace:
        name: test-place
    drivers:
      SerialDriver: {}
      ShellDriver:
        prompt: 'root@[\w-]+:[^ ]+ '
        login_prompt: ' login: '
        username: 'root'
      IMXUSBDriver: {}
      MyStrategy: {}
tools:
  imx-usb-loader: &quot;/opt/lg-tools/imx-usb-loader&quot;
imports:
  - mystrategy.py
</pre>
<h3>SEE ALSO</h3>
<p><b>labgrid-client</b>(1), <b>labgrid-exporter</b>(1)</p> <h2>AUTHOR</h2>
<p>Jan Luebbe, Rouven Czerwinski</p> <h2>COPYRIGHT</h2>
<p>2016-2025 Pengutronix, Jan Luebbe and Rouven Czerwinski</p>

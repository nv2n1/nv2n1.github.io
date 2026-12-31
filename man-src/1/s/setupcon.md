---

title: "setupcon(1)"
name: "setupcon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setupcon/"
description: "setupcon – sets up the font and the keyboard on the console"
---

<p>setupcon – sets up the font and the keyboard on the console</p>
 <h2>SYNOPSIS</h2>
<pre><code>setupcon [OPTION]... [VARIANT]</code></pre><h2>DESCRIPTION</h2>
<p><b>setupcon</b> is a program for fast and easy setup of the font and the keyboard on the console. Most of the time you invoke <b>setupcon</b> without arguments. The keyboard configuration is specified in <i>~/.keyboard</i> or <i>/etc/default/keyboard</i>. The font configuration is specified in <i>~/.console-setup</i> or <i>/etc/default/console-setup</i>. Consult <b><a href="/docs/linux/man/5-keyboard/">keyboard</a></b>(5) and <b><a href="/docs/linux/man/5-console-setup/">console-setup</a></b>(5) for instructions how to configure these two files.</p>
<p>If you have to switch often between different encodings, keyboards or languages, you can prepare several alternative configuration files for <b>setupcon</b>. Suppose that most of the time you will use Greek language with Greek keyboard layout, but sometimes you need to type in German with German keyboard layout. In this situation you should customize the main configuration files (<i>keyboard</i> and <i>console-setup</i>) for Greek. Also, create alternative configuration files for German named <i>keyboard.german</i> and <i>console-setup.german</i>. Then in order to configure the console for Greek you will simply run the command with no arguments: <i>setupcon</i> and in order to configure the console for German you will use <i>setupcon german</i>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><i>VARIANT</i></dt> 
<dd>Specifies which configuration file to use. With no variant, the configuration files of <b>setupcon</b> are named <i>console-setup</i> and <i>keyboard</i>. On the other hand, if you use e.g. <i>chukchi</i> as <i>VARIANT</i> then the configuration files are <i>console-setup.chukchi</i> and <i>keyboard.chukchi</i>. In this way you can have easy access to several different configurations - for example one for the Chukchi language and another for the default configuration.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be more verbose. Use this option if something goes wrong or while experimenting with the configuration files.  </dd> 
<dt><b>-k</b>, <b>--keyboard-only</b></dt> 
<dd>Setup the keyboard only, do not setup the font or the terminal. On Linux it is enough to do this configuration only once.  </dd> 
<dt><b>-f</b>, <b>--font-only</b></dt> 
<dd>Setup the font only, do not setup the keyboard or the terminal. On Linux this configuration should be repeated each time a new console driver is activated (for example when the frame buffer becomes active).  </dd> 
<dt><b>-t</b>, <b>--terminal-only</b></dt> 
<dd>Setup the terminal only, do not setup the keyboard or the font.  </dd> 
<dt><b>--current-tty</b></dt> 
<dd>Setup the only the current virtual terminal.  </dd> 
<dt><b>--force</b></dt> 
<dd>Do not check whether we are on the console. Notice that you can be forced to hard-reboot your computer if you run <b>setupcon</b> with this option and the screen is controlled by a X server.  </dd> 
<dt><b>--save</b></dt> 
<dd>This option can be useful if you want to use <b>setupcon</b> early in the boot process while <i>/usr</i> is not yet mounted and the required data are not available. This option will make <b>setupcon</b> copy the required files in <i>/etc/console-setup/</i> in order to make them available before <i>/usr</i> is mounted. If you use <b>setupcon</b> early in the boot process, then you should run it with this option after every change of the console configuration.  </dd> 
<dt><b>--save-only</b></dt> 
<dd>The same as <i>--save</i>, but does not setup anything. This option can be useful if you want to save the required files while the screen is controlled by a X server.  </dd> 
<dt><b>--save-keyboard </b><i>FILE</i></dt> 
<dd>For use by initrd builders. Do not configure anything. Save an usable keyboard layout in <i>FILE</i>.  </dd> 
<dt><b>--setup-dir </b><i>DIR</i></dt> 
<dd>For use by initrd builders. Do not configure anything. Arrange in the directory <i>DIR</i> everything necessary in order to configure the console. The file <i>DIR/morefiles</i> lists all binaries the initrd builder has to install in the initrd image. All other files in <i>DIR</i> have to be copied unchanged in the initrd. In order to configure the console one has to run the script <i>DIR/bin/setupcon</i>.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information.  </dd>
</dl> <h2>FILES</h2>
<p><i>~/.console-setup</i> <br/> <i>~/.keyboard</i> <br/> <i>/etc/default/console-setup</i> <br/> <i>/etc/default/keyboard</i> <br/> <i>/etc/default/console-setup.VARIANT</i> <br/> <i>/etc/default/keyboard.VARIANT</i> <br/> <i>/etc/console-setup/</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-keyboard/">keyboard</a></b>(5), <b><a href="/docs/linux/man/5-console-setup/">console-setup</a></b>(5)</p>

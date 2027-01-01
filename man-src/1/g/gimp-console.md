---

title: "gimp-console(1)"
name: "gimp-console"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gimp-console/"
description: "gimp – an image manipulation and paint program."
---

<p>gimp – an image manipulation and paint program.</p>

 <h2>SYNOPSIS</h2>
<p>gimp [-h] [--help] [--help-all] [--help-gegl] [--help-gtk] [-v] [--version] [--license] [--verbose] [-n] [--new-instance] [-a] [--as-new] [-i] [--no-interface] [-d] [--no-data] [-f] [--no-fonts] [-s] [--no-splash] [--no-shm] [--no-cpu-accel] [--display display] [--session &lt;name&gt;] [-g] [--gimprc &lt;gimprc&gt;] [--system-gimprc &lt;gimprc&gt;] [--dump-gimprc] [--console-messages] [--debug-handlers] [--stack-trace-mode &lt;mode&gt;] [--pdb-compat-mode &lt;mode&gt;] [--batch-interpreter &lt;procedure&gt;] [-b] [--batch &lt;command&gt;] [--quit] [--show-playground] [--show-debug-menu] [--g-fatal-warnings] [filename] ...</p><p>gimp-console [-h] [--help] [--help-all] [--help-gegl] [--help-gtk] [-v] [--version] [--license] [--verbose] [-n] [--new-instance] [-a] [--as-new] [-d] [--no-data] [-f] [--no-fonts] [-s] [--no-splash] [--no-shm] [--no-cpu-accel] [--display display] [--session &lt;name&gt;] [-g] [--gimprc &lt;gimprc&gt;] [--system-gimprc &lt;gimprc&gt;] [--dump-gimprc] [--console-messages] [--debug-handlers] [--stack-trace-mode &lt;mode&gt;] [--pdb-compat-mode &lt;mode&gt;] [--batch-interpreter &lt;procedure&gt;] [-b] [--batch &lt;command&gt;] [--quit] [--show-playground] [--show-debug-menu] [--g-fatal-warnings] [filename] ...</p><h2>DESCRIPTION</h2>
<p>GIMP is an acronym for <i>GNU Image Manipulation Program</i>. It is Community-driven Free Software for high-end image creation and manipulation.</p>
<p>It is used to edit and manipulate images. It can load and save a variety of image formats and can be used to convert between formats.</p>
<p>GIMP can also be used as a paint program. It features a set of drawing and painting tools such as airbrush, clone, pencil, and paint brush. Painting and drawing tools can be applied to an image with a variety of paint modes. It also offers an extensive array of selection tools like rectangle, ellipse, fuzzy select, bezier select, intelligent scissors, and select by color.</p>
<p>GIMP offers a variety of plug-ins that perform a variety of image manipulations. Examples include bumpmap, edge detect, gaussian blur, and many others. In addition, GIMP has several scripting extensions which allow for advanced non-interactive processing and creation of images.</p>
<p>GIMP ships with a second binary called <i>gimp-console</i>. This binary is a console-only version and behaves as if <i>gimp</i> was called with the --no-interface command-line option.</p>
<p>On platforms with the D-Bus message bus system, GIMP will by default check if an instance is already running in this user session. If it detects that, it will pass all filenames given on the command-line to the already running GIMP instance and quit.</p>

 <h2>OPTIONS</h2>
<p>GIMP accepts the following options:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show GIMP command-line options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all command-line options.</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK command-line options.</dd> 
<dt><b>--help-gegl</b></dt> 
<dd>Show GEGL command-line options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output version information and exit. When combined with the --verbose option, version information about libraries used by GIMP is shown as well.</dd> 
<dt><b>--license</b></dt> 
<dd>Output license information and exit.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Be verbose and create information on standard output.</dd> 
<dt><b>-n, --new-instance</b></dt> 
<dd>Do not attempt to reuse an already running GIMP instance. Always start a new one.</dd> 
<dt><b>-a, --as-new</b></dt> 
<dd>Open filenames passed on the command-line as new images, don't set the filename on them.</dd> 
<dt><b>-i, --no-interface</b></dt> 
<dd>Run without a user interface.</dd> 
<dt><b>-d, --no-data</b></dt> 
<dd>Do not load patterns, gradients, palettes, or brushes. Often useful in non-interactive situations where startup time is to be minimized.</dd> 
<dt><b>-f, --no-fonts</b></dt> 
<dd>Do not load any fonts. No text functionality will be available if this option is used.</dd> 
<dt><b>-s, --no-splash</b></dt> 
<dd>Do not show the splash screen.</dd> 
<dt><b>--no-shm</b></dt> 
<dd>Do not use shared memory between GIMP and its plug-ins. Instead of using shared memory, GIMP will send the data via pipe. This will result in slower performance than using shared memory.</dd> 
<dt><b>--no-cpu-accel</b></dt> 
<dd>Do not use CPU accelerations such as MMX or SSE even if GIMP detects that your CPU provides this functionality.</dd> 
<dt><b>--session <i>&lt;name&gt;</i></b></dt> 
<dd>Use a different sessionrc for this GIMP session. The given session name is appended to the default sessionrc filename.</dd> 
<dt><b>-g, --gimprc <i>&lt;gimprc&gt;</i></b></dt> 
<dd>Use an alternative gimprc instead of the default one. Useful in cases where plug-in paths or machine specs may be different.</dd> 
<dt><b>--system-gimprc <i>&lt;gimprc&gt;</i></b></dt> 
<dd>Use an alternate system gimprc file.</dd> 
<dt><b>--dump-gimprc</b></dt> 
<dd>Output a gimprc file with default settings.</dd> 
<dt><b>--debug-handlers</b></dt> 
<dd>Enable debugging signal handlers.</dd> 
<dt><b>-c, --console-messages</b></dt> 
<dd>Do not popup dialog boxes on errors or warnings. Print the messages on the console instead.</dd> 
<dt><b>--stack-trace-mode <i>{never|query|always}</i></b></dt> 
<dd>If a stack-trace should be generated in case of fatal signals.</dd> 
<dt><b>--pdb-compat-mode <i>{off|on|warn}</i></b></dt> 
<dd>If the PDB should provide aliases for deprecated functions.</dd> 
<dt><b>--batch-interpreter <i>&lt;procedure&gt;</i></b></dt> 
<dd>Specifies the procedure to use to process batch events. The default is to let Script-Fu evaluate the commands.</dd> 
<dt><b>-b, --batch <i>&lt;command&gt;</i></b></dt> 
<dd>Execute <i>&lt;command&gt;</i> non-interactively. This option may appear multiple times. The <i>&lt;command&gt;</i> is passed to the batch interpreter. When <i>&lt;command&gt;</i> is <b>-</b> the commands are read from standard input.</dd> 
<dt><b>--quit</b></dt> 
<dd>Immediately quit GIMP after opening images and running batch commands. This is useful when you run GIMP non-interactively through command line to process images with --batch-interpreter and --batch. Unless your batch scripts contain any interactive logic allowing to communicate with them, you usually want the process to end when it's done.</dd> 
<dt><b>--display <i>display</i></b></dt> 
<dd>Use the designated X display.</dd> 
<dt><b>--show-playground</b></dt> 
<dd>The Preferences dialog will now contain a &quot;Playground&quot; page where you can enable experimental features. These features should be used at your own risk since they are hidden for a reason. If you already enabled an experimental feature, this page will always be visible, even without the option.</dd> 
<dt><b>--show-debug-menu</b></dt> 
<dd>With this option, the &quot;File&quot; menu will contain a &quot;Debug&quot; submenu, containing a few debugging actions. This is usually only useful for developers.</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal. This is usually used for easier debugging in a debugger. Most people have no reasons to set this option.   </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>GIMP respects a number of environment variables.</p>
<dl> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>as the base directory relative to which user-specific configuration files should be written, per the XDG Base Directory Specification. <p>This is the preferred way to select a custom configuration directory and the only one which will also ensure that configuration file formats are properly migrated across versions.</p> </dd> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>GIMP3_DIRECTORY</b></dt> 
<dd>to get the name of the personal GIMP directory. If unset $XDG_CONFIG_HOME/GIMP/3.2 is used. If this is an absolute path, it is used as is. If it is a relative path, it is taken to be a subdirectory of <b>$XDG_CONFIG_HOME</b>. <p>This is a legacy environment variable, whose use is discouraged. In particular, it will prevent GIMP to migrate configuration file formats across version updates.</p> </dd> 
<dt><b>GIMP3_DATADIR</b></dt> 
<dd>to get the base location for data files such as brushes and patterns. If unset /usr/share/gimp/3.0 is used.</dd> 
<dt><b>GIMP3_LOCALEDIR</b></dt> 
<dd>to get the base location for translations. If unset /usr/share/locale is used.</dd> 
<dt><b>GIMP3_PLUGINDIR</b></dt> 
<dd>to get the base location for plug-ins and modules. If unset /usr/lib/aarch64-linux-gnu/gimp/3.0 is used.</dd> 
<dt><b>GIMP3_SYSCONFDIR</b></dt> 
<dd>to get the location of configuration files. If unset /etc/gimp/3.0 is used.</dd> 
<dt><b>GIMP3_CACHEDIR</b></dt> 
<dd>to get the location for caches files. If unset the system default for per-user cached files is used.</dd> 
<dt><b>GIMP3_TEMPDIR</b></dt> 
<dd>to get the location of temporary files. If unset the system default for temporary files is used. <p>On Linux GIMP can be compiled with support for binary relocatibility. This will cause data, plug-ins and configuration files to be searched relative to the location of the gimp executable file unless overridden by the environment variables mentioned above.</p> </dd> 
<dt><b>GIMP_DEBUG_FONTS</b></dt> 
<dd>to get a list of unsupported fonts printed on <i>stderr</i> when starting GIMP, with an information message explaining why, for each file.</dd> 
<dt><b>GIMP_BATCH_INTERPRETER</b></dt> 
<dd>to set the batch interpreter to be used. <p>This is a legacy environment variable, whose use is discouraged. We recommend using --batch-interpreter option instead for every batch call.</p>   </dd>
</dl> <h2>FILES</h2>
<p>GIMP's data files are stored in /usr/share/gimp/3.0, where ${datarootdir} is set on install, but is typically /usr/share. GIMP's system-wide configuration files are stored in /etc/gimp/3.0, where ${prefix} is typically /usr.</p>
<p>Most GIMP configuration is read in from the user's init file, $XDG_CONFIG_HOME/GIMP/3.2/gimprc. The system wide equivalent is in /etc/gimp/3.0/gimprc. The system wide file is parsed first and the user gimprc can override the system settings. /etc/gimp/3.0/gimprc_user is the default gimprc placed in users' home directories the first time GIMP is run.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/devicerc - holds settings for input devices together with the tool, colors, brush, pattern and gradient associated to that device.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/gtkrc - users set of GIMP-specific GTK config settings. Options such as widget color and fonts sizes can be set here.</p>
<p>/etc/gimp/3.0/gtkrc - system wide default set of GIMP-specific GTK config settings.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/shortcutsrc - user's set of keybindings.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/parasiterc - Stores all persistent GIMP parasites. This file will be rewritten every time you quit GIMP.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/sessionrc - This file takes session-specific info (that is info, you want to keep between two GIMP sessions). You are not supposed to edit it manually, but of course you can do. This file will be entirely rewritten every time you quit GIMP. If this file isn't found, defaults are used.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/templaterc - Image templates are kept in this file. New images can conveniently created from these templates. If this file isn't found, defaults are used.</p>
<p>/etc/gimp/3.0/unitrc - default user unit database. It contains the unit definitions for centimeters, meters, feet, yards, typographic points and typographic picas and is placed in users home directories the first time GIMP is ran. If this file isn't found, defaults are used.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/unitrc - This file contains your user unit database. You can modify this list with the unit editor. You are not supposed to edit it manually, but of course you can do. This file will be entirely rewritten every time you quit GIMP.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/plug-ins - location of user installed plug-ins.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/pluginrc - plug-in initialization values are stored here. This file is parsed on startup and regenerated if need be.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/modules - location of user installed modules.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/tmp - default location that GIMP uses as temporary space.</p>
<p>/usr/share/gimp/3.0/brushes - system wide brush files.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/brushes - user created and installed brush files. These files are in the .gbr, .gih or .vbr file formats.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/curves - Curve profiles and presets as saved from the Curves tool.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/gimpressionist - Presets and user created brushes and papers are stored here.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/levels - Level profiles and presets as saved from the Levels tool.</p>
<p>/usr/share/gimp/3.0/palettes - the system wide palette files.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/palettes - user created and modified palette files. This files are in the .gpl format.</p>
<p>/usr/share/gimp/3.0/patterns - basic set of patterns for use in GIMP.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/patterns - user created and installed gimp pattern files. This files are in the .pat format.</p>
<p>/usr/share/gimp/3.0/gradients - standard system wide set of gradient files.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/gradients - user created and installed gradient files.</p>
<p>/usr/share/gimp/3.0/scripts - system wide directory of scripts used in Script-Fu and other scripting extensions.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/scripts - user created and installed scripts.</p>
<p>/usr/share/gimp/3.0/gflares - system wide directory used by the gflare plug-in.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/gflares - user created and installed gflare files.</p>
<p>/usr/share/gimp/3.0/gfig - system wide directory used by the gfig plug-in.</p>
<p>$XDG_CONFIG_HOME/GIMP/3.2/gfig - user created and installed gfig files.</p>
<p>/usr/share/gimp/3.0/images/gimp-splash.png - the default image used for the GIMP splash screen.</p>
<p>/usr/share/gimp/3.0/images/gimp-logo.png - image used in the GIMP about dialog.</p>
<p>/usr/share/gimp/3.0/tips/gimp-tips.xml - tips as displayed in the &quot;Tip of the Day&quot; dialog box.</p>

 <h2>SPLASH IMAGES</h2>
<p>GIMP comes with a default image for the splash screen but it allows system administrators and users to customize the splash screen by providing other images. The image to be used with the splash screen is chosen as follows:</p>

<dl> 
<dt>1.</dt> 
<dd>GIMP tries to load a random splash screen from the directory $XDG_CONFIG_HOME/GIMP/3.2/splashes.</dd> 
<dt>2.</dt> 
<dd>It then falls back to using $XDG_CONFIG_HOME/GIMP/3.2/gimp-splash.png.</dd> 
<dt>3.</dt> 
<dd>If the user didn't install any custom splash images, a random image is picked from /usr/share/gimp/3.0/splashes.</dd> 
<dt>4.</dt> 
<dd>As a last resort, GIMP uses the default splash image located at /usr/share/gimp/3.0/images/gimp-splash.png.   </dd>
</dl> <h2>SUGGESTIONS AND BUG REPORTS</h2>
<p>Any bugs found should be reported to the online bug-tracking system available on the web at https://gitlab.gnome.org/GNOME/gimp/issues. Before reporting bugs, please check to see if the bug has already been reported.</p>
<p>When reporting GIMP bugs, it is important to include a reliable way to reproduce the bug, version number of GIMP (and probably GTK), OS name and version, and any relevant hardware specs. If a bug is causing a crash, it is very useful if a stack trace can be provided. And of course, patches to rectify the bug are even better.</p>

 <h2>OTHER INFO</h2>
<p>The canonical place to find GIMP info is at https://www.gimp.org/. Here you can find links to just about many other GIMP sites, tutorials, data sets, mailing list archives, and more.</p>
<p>There is also a GIMP User Manual available at https://docs.gimp.org/ that goes into much more detail about the interactive use of GIMP.</p>
<p>The latest versions of GIMP and our core libs are always available at https://download.gimp.org/.</p>

 <h2>AUTHORS</h2>
<p>Spencer Kimball, Peter Mattis and the GIMP Development Team.</p>
<p>With patches, fixes, plug-ins, extensions, scripts, translations, documentation and more from lots and lots of people all over the world.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gimprc/">gimprc</a></b>(5), <b>gimptool</b>(1),</p>

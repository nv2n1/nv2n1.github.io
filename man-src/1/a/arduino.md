---

title: "arduino(1)"
name: "arduino"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arduino/"
description: "arduino – Integrated development environment for Arduino boards"
---

<p>arduino – Integrated development environment for Arduino boards</p> <h2>SYNOPSIS</h2>
<p>arduino [FILE.ino...]</p><p>arduino [--verify|--upload] [--board package:arch:board[:parameters]] [--port portname] [--pref name=value] [-v|--verbose] [--preserve-temp-files] [FILE.ino]</p><p>arduino [--get-pref [preference]]</p><p>arduino [--install-boards package name:platform architecture[:version]]</p><p>arduino [--install-library library name[:version][,library name[:version],library name[:version]]</p><p>arduino [--version]</p><h2>DESCRIPTION</h2>
<p>The <i>arduino</i> integrated development environment allows editing, compiling and uploading sketches (programs) for Arduino (and compatible) microcontroller boards.</p>
<p>Normally, running the arduino command starts the IDE, optionally loading any .ino files specified on the commandline.</p>
<p>Alternatively, if any of the following command line options is given, no graphical interface will be shown and instead a one-off verify (compile) or upload will be done. A single .ino file should be given. If the sketch contains multiple .ino files, any one can be specified on the commandline, but the entire sketch will be compiled.</p>
<p>When running in a one-off mode, it might be useful to set the <b>build.path</b> preference to allow keeping intermediate build results between multiple runs and only recompile the files that changed.</p>
<p>Note that on MacOS X, the main executable is <i>Arduino.app/Contents/MacOS/Arduino</i> instead of <i>arduino</i>.</p>
<p>Note that on Windows, due to the diffence between GUI and console apps, that the <i>arduino_debug.exe</i> is the appropriate executable to use if you want to use the majority of these command line options. The <i>arduino.exe</i> GUI version of the launcher <b>may</b> perform some of the functions described below, but will not output any messages to the console, meaning it is pretty useless if you want any feedback or to be able to keep log files for automated testing, etc.</p>
<p>ACTIONS</p>
<p><b>--verify</b></p>
<p>Build the sketch.</p>
<p><b>--upload</b></p>
<p>Build and upload the sketch.</p>
<p><b>--get-pref</b> [<i>preference</i>]</p>
<p>Prints the value of the given preference to the standard output stream. When the value does not exist, nothing is printed and the exit status is set (see EXIT STATUS below). If no preference is given as parameter, it prints all preferences.</p>
<p><b>--install-boards</b> <i>package name</i>:<i>platform architecture</i>[:<i>version</i>]</p>
<p>Fetches available board support (platform) list and install the specified one, along with its related tools. If <i>version</i> is omitted, the latest is installed. If a platform with the same version is already installed, nothing is installed and program exits with exit code 1. If a platform with a different version is already installed, it’s replaced.</p>
<p><b>--install-library</b> <i>library name</i>[:<i>version</i>]</p>
<p>Fetches available libraries list and install the specified one. If <i>version</i> is omitted, the latest is installed. If a library with the same version is already installed, nothing is installed and program exits with exit code 1. If a library with a different version is already installed, it’s replaced. Multiple libraries can be specified, separated by a comma.</p>
<p><b>--version</b></p>
<p>Print the version information and exit.</p> <h2>OPTIONS</h2>
<p><b>--board</b> <i>package</i>:<i>arch</i>:<i>board</i>[:<i>parameters</i>]</p>
<p>Select the board to compile for.</p>
<p>•<i>package</i> is the identifier of the vendor (the first level folders inside the <i>hardware</i> directory). Default arduino boards use <i>arduino</i>.</p>

<p>•<i>architecture</i> is the architecture of the board (second level folders inside the <i>hardware</i> directory). Default arduino boards use either <b>arduino:avr</b> for all AVR-based boards (like Uno, Mega or Leonardo) or <b>arduino:sam</b> for 32bit SAM-based boards (like Arduino Due).</p>

<p>•<i>board</i> is the actual board to use, as defined in <i>boards.txt</i> contained in the architecture folder selected. For example, <b>arduino:avr:uno</b> for the Arduino Uno, <b>arduino:avr:diecimila</b> for the Arduino Duemilanove or Diecimila, or <b>arduino:avr:mega</b> for the Arduino Mega.</p>

<p>•<i>parameters</i> is a comma-separated list of boards specific parameters that are normally shown under submenus of the &quot;Tools&quot; menu. For example <b>arduino:avr:nano:cpu=atmega168</b> to Select the mega168 variant of the Arduino Nano board.</p> 
<p>If this option is not passed, the value from the current preferences is used (e.g., the last board selected in the IDE).</p>
<p><b>--port</b> <i>portname</i></p>
<p>Select the serial port to perform upload of the sketch. On linux and MacOS X, this should be the path to a device file (e.g., <b>/dev/ttyACM0</b>). On Windows, this should be the name of the serial port (e.g., <b>COM3</b>).</p>

<p>If this option is not passed, the value from the current preferences is used (e.g., the last port selected in the IDE).</p>
<p><b>--verbose-build</b></p>
<p>Enable verbose mode during build. If this option is not given, verbose mode during build is <b>disabled</b> regardless of the current preferences.</p>
<p><b>--preserve-temp-files</b></p>
<p>Keep temporary files (preprocessed sketch, object files...) after termination. If omitted, temporary files are deleted.</p>

<p>This option is only valid together with <b>--verify</b> or <b>--upload</b>.</p>
<p><b>--useprogrammer</b></p>
<p>Upload using a programmer. Set if you’re using an external programmer, or using the Arduino as ISP.</p>
<p><b>--verbose-upload</b></p>
<p>Enable verbose mode during upload. If this option is not given, verbose mode during upload is <b>disabled</b> regardless of the current preferences.</p>

<p>This option is only valid together with <b>--verify</b> or <b>--upload</b>.</p>
<p><b>-v, --verbose</b></p>
<p>Enable verbose mode during build and upload. This option has the same effect of using both <b>--verbose-build</b> and <b>--verbose-upload</b>.</p>

<p>This option is only valid together with <b>--verify</b> or <b>--upload</b>.</p>
<p><b>--preferences-file</b> <i>filename</i></p>
<p>Read and store preferences from the specified <i>filename</i> instead of the default one.</p>
<p><b>--pref</b> <i>name</i>=<i>value</i></p>
<p>Sets the preference <i>name</i> to the given <i>value</i>.</p>

<p>Note that the preferences you set with this option are not validated: Invalid names will be set but never used, invalid values might lead to an error later on.</p>
<p><b>--save-prefs</b></p>
<p>Save any (changed) preferences to <b>preferences.txt</b>. In particular <b>--board</b>, <b>--port</b>, <b>--pref</b>, <b>--verbose</b>, <b>--verbose-build</b> and <b>--verbose-upload</b> may alter the current preferences.</p> <h2>PREFERENCES</h2>
<p>Arduino keeps a list of preferences, as simple name and value pairs. Below, a few of them are documented but a lot more are available.</p>
<p><b>sketchbook.path</b></p>
<p>The path where sketches are (usually) stored. This path can also contain some special subdirectories (see FILES below).</p>
<p><b>update.check</b></p>
<p>When set to true, the IDE checks for a new version on startup.</p>
<p><b>editor.external</b></p>
<p>When set to true, use an external editor (the IDE does not allow editing and reloads each file before verifying).</p>
<p><b>build.path</b></p>
<p>The path to use for building. This is where things like the preprocessed .cpp file, compiled .o files and the final .hex file go.</p>

<p>If set, this directory should already exist before running the arduino command.</p>

<p>If this preference is not set (which is normally the case), a new temporary build folder is created on every run and deleted again when the application is closed.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Build failed or upload failed</p>
<p><b>2</b></p>
<p>Sketch not found</p>
<p><b>3</b></p>
<p>Invalid (argument for) commandline option</p>
<p><b>4</b></p>
<p>Preference passed to <b>--get-pref</b> does not exist</p> <h2>FILES</h2>
<p><b>%LOCALAPPDATA%/Arduino15/preferences.txt</b> (Windows), <b>~/Library/Arduino15/preferences.txt</b> (Max OS X), <b>~/.arduino15/preferences.txt</b> (Linux)</p>
<p>This file stores the preferences used for the IDE, building and uploading sketches.</p>
<p><b>My Documents/Arduino/</b> (Windows), <b>~/Documents/Arduino/</b> (Mac OS X), <b>~/Arduino/</b> (Linux)</p>
<p>This directory is referred to as the &quot;Sketchbook&quot; and contains the user’s sketches. The path can be changed through the <b>sketchbook.path</b> preference.</p>

<p>Apart from sketches, three special directories can be inside the sketchbook:</p><p><b>libraries</b></p>
<p>Libraries can be put inside this directory, one library per subdirectory.</p>
<p><b>hardware</b></p>
<p>Support for third-party hardware can be added through this directory.</p>
<p><b>tools</b></p>
<p>External code-processing tools (that can be run through the Tools menu of the IDE) can be added here.</p> <h2>EXAMPLES</h2>
<p>Start the Arduino IDE, with two files open:</p>
 <pre>arduino /path/to/sketch/sketch.ino /path/to/sketch/extra.ino</pre> <p>Compile and upload a sketch using the last selected board and serial port</p>
 <pre>arduino --upload /path/to/sketch/sketch.ino</pre> <p>Compile and upload a sketch to an Arduino Nano, with an Atmega168 CPU, connected on port <i>/dev/ttyACM0</i>:</p>
 <pre>arduino --board arduino:avr:nano:cpu=atmega168 --port /dev/ttyACM0 --upload /path/to/sketch/sketch.ino</pre> <p>Compile a sketch, put the build results in the <i>build</i> directory an re-use any previous build results in that directory.</p>
 <pre>arduino --pref build.path=/path/to/sketch/build --verify /path/to/sketch/sketch.ino</pre> <p>Change the selected board and build path and do nothing else.</p>
 <pre>arduino --pref build.path=/path/to/sketch/build --board arduino:avr:uno --save-prefs</pre> <p>Install latest SAM board support</p>
 <pre>arduino --install-boards &quot;arduino:sam&quot;</pre> <p>Install AVR board support, 1.6.2</p>
 <pre>arduino --install-boards &quot;arduino:avr:1.6.2&quot;</pre> <p>Install Bridge library version 1.0.0</p>
 <pre>arduino --install-library &quot;Bridge:1.0.0&quot;</pre> <p>Install Bridge and Servo libraries</p>
 <pre>arduino --install-library &quot;Bridge:1.0.0,Servo:1.2.0&quot;</pre> <h2>HISTORY</h2>
<p>1.5.2</p>
<p>Added initial commandline support. This introduced <b>--verify</b>, <b>--upload</b>, <b>--board</b>, <b>--port</b>, <b>--verbose</b> and <b>-v</b>.</p>
<p>1.5.5</p>
<p>Added support for board-specific parameters to <b>--board</b>.</p>

<p>Sketch filenames are now interpreted relative to the current directory instead of the location of the arduino command itself.</p>
<p>1.5.6</p>
<p>Introduced <b>--pref</b>, <b>--preferences-file</b>, <b>--verbose-build</b> and <b>--verbose-upload</b>.</p>

<p>Preferences set through --pref are remembered, preferences set through <b>--board</b>, <b>--port</b> or the <b>--verbose</b> options are not.</p>

<p>When running with <b>--verify</b> or <b>--upload</b>, the full GUI is no longer shown. Error messages still use a graphical popup and on Windows, the splash screen is still shown.</p>
<p>1.5.8</p>
<p>Introduced <b>--save-prefs</b>.</p>
<p>1.6.2</p>
<p>Main executable in MacOS X changed from <i>Arduino.app/Contents/MacOS/JavaApplicationStub</i> to <i>Arduino.app/Contents/MacOS/Arduino</i>.</p>
<p>1.6.4</p>
<p>Introduced <b>--install-boards</b> and <b>--install-library</b>.</p>

<p><b>--pref</b> options are now not saved to the preferences file, just like <b>--board</b> and <b>--port</b>, unless <b>--save-prefs</b> is specified.</p>

<p>A path passed to <b>--preferences-file</b>, or set in the <b>build.path</b>, <b>preferences.path</b> or <b>settings.path</b> is now interpreted relative to the current directory instead of the location of the arduino command itself.</p> <h2>RESOURCES</h2>
<p>Web site: http://www.arduino.cc/</p>
<p>Help on projects and programming: http://forum.arduino.cc/</p>
<p>Report bugs: http://github.com/arduino/Arduino/issues</p>
<p>IDE and framework development mailing list: https://groups.google.com/a/arduino.cc/forum/#!forum/developers</p>

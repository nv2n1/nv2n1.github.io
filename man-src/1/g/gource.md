---

title: "gource(1)"
name: "gource"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gource/"
description: "Gource – a software version control visualization"
---

<p>Gource – a software version control visualization</p> <h2>SYNOPSIS</h2>
<pre><code>gource [options] [path]</code></pre><h2>DESCRIPTION</h2>
<p><i>gource</i> is an OpenGL-based 3D visualisation tool for source control repositories.</p>
<p>The repository is displayed as a tree where the root of the repository is the centre, directories are branches and files are leaves. Contributors to the source code appear and disappear as they contribute to specific files and directories.</p> <h2>REQUIREMENTS</h2>
<p><i>gource</i> requires a OpenGL capable video card to run.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Help ('<b>-H</b>' for extended help).</dd> 
<dt><b>-WIDTHxHEIGHT, --viewport WIDTHxHEIGHT</b></dt> 
<dd>Set the viewport size. If -f is also supplied, will attempt to set the video mode to this also. Add ! to make the window non-resizable.</dd> 
<dt><b>-f</b></dt> 
<dd>Fullscreen.</dd> 
<dt><b>--screen SCREEN</b></dt> 
<dd>Set the number of the screen to display on.</dd> 
<dt><b>--high-dpi</b></dt> 
<dd>Request a high DPI display when creating the window. <p>On some platforms such as MacOS, the window resolution is specified in points instead of pixels. The --high-dpi flag may be required to access some higher resolutions.</p> <p>E.g. requesting a high DPI 800x600 window may produce a window that is 1600x1200 pixels.</p>  </dd> 
<dt><b>--window-position XxY</b></dt> 
<dd>Initial window position on your desktop which may be made up of multiple monitors. <p>This will override the screen setting so don't specify both.</p> </dd> 
<dt><b>--frameless</b></dt> 
<dd>Frameless window.</dd> 
<dt><b>--transparent</b></dt> 
<dd>Make the background transparent. Only really useful for screenshots.</dd> 
<dt><b>--start-date &quot;YYYY-MM-DD hh:mm:ss +tz&quot;</b></dt> 
<dd>Start with the first entry after the supplied date and optional time. <p>If a time zone offset isn't specified the local time zone is used.</p> <p>Example accepted formats:</p> <p> <br/> &quot;2012-06-30&quot; <br/> &quot;2012-06-30 12:00&quot; <br/> &quot;2012-06-30 12:00:00 +12&quot;</p> </dd> 
<dt><b>--stop-date &quot;YYYY-MM-DD hh:mm:ss +tz&quot;</b></dt> 
<dd>Stop at the last entry prior to the supplied date and optional time. <p>Uses the same format as --start-date.</p> </dd> 
<dt><b>-p, --start-position POSITION</b></dt> 
<dd>Begin at some position in the log (between 0.0 and 1.0 or 'random').</dd> 
<dt><b>--stop-position POSITION</b></dt> 
<dd>Stop (exit) at some position in the log (does not work with STDIN).</dd> 
<dt><b>-t, --stop-at-time SECONDS</b></dt> 
<dd>Stop (exit) after a specified number of seconds.</dd> 
<dt><b>--stop-at-end</b></dt> 
<dd>Stop (exit) at the end of the log / stream.</dd> 
<dt><b>--loop</b></dt> 
<dd>Loop back to the start of the log when the end is reached.</dd> 
<dt><b>--loop-delay-seconds SECONDS</b></dt> 
<dd>Seconds to delay before looping.</dd> 
<dt><b>-a, --auto-skip-seconds SECONDS</b></dt> 
<dd>Automatically skip to next entry if nothing happens for a specified number of seconds.</dd> 
<dt><b>-s, --seconds-per-day SECONDS</b></dt> 
<dd>Speed of simulation in seconds per day.</dd> 
<dt><b>--realtime</b></dt> 
<dd>Realtime playback speed.</dd> 
<dt><b>--no-time-travel</b></dt> 
<dd>Use the time of the last commit if the time of a commit is in the past.</dd> 
<dt><b>--author-time</b></dt> 
<dd>Use the timestamp of the author instead of the timestamp of the committer.</dd> 
<dt><b>-c, --time-scale SCALE</b></dt> 
<dd>Change simulation time scale. This affects the movement speed of user avatars. <p>E.g. 0.5 for half speed, 2 for double speed.</p> </dd> 
<dt><b>-i, --file-idle-time SECONDS</b></dt> 
<dd>Time in seconds files remain idle before they are removed or 0 for no limit.</dd> 
<dt><b>--file-idle-time-at-end SECONDS</b></dt> 
<dd>Time in seconds files remain idle at the end before they are removed.</dd> 
<dt><b>-e, --elasticity FLOAT</b></dt> 
<dd>Elasticity of nodes.</dd> 
<dt><b>-b, --background-colour FFFFFF</b></dt> 
<dd>Background colour in hex.</dd> 
<dt><b>--background-image IMAGE</b></dt> 
<dd>Set a background image.</dd> 
<dt><b>--title TITLE</b></dt> 
<dd>Set a title</dd> 
<dt><b>--font-file FILE</b></dt> 
<dd>Specify the font. Should work with most font file formats supported by FreeType, such as TTF and OTF, among others.</dd> 
<dt><b>--font-scale SCALE</b></dt> 
<dd>Scale the size of all fonts.</dd> 
<dt><b>--font-size SIZE</b></dt> 
<dd>Font size used by the date and title.</dd> 
<dt><b>--file-font-size SIZE</b></dt> 
<dd>Font size of filenames.</dd> 
<dt><b>--dir-font-size SIZE</b></dt> 
<dd>Font size of directory names.</dd> 
<dt><b>--user-font-size SIZE</b></dt> 
<dd>Font size of user names.</dd> 
<dt><b>--font-colour FFFFFF</b></dt> 
<dd>Font colour used by the date and title in hex.</dd> 
<dt><b>--key</b></dt> 
<dd>Show file extension key.</dd> 
<dt><b>--logo IMAGE</b></dt> 
<dd>Logo to display in the foreground.</dd> 
<dt><b>--logo-offset XxY</b></dt> 
<dd>Offset position of the logo.</dd> 
<dt><b>--date-format FORMAT</b></dt> 
<dd>Specify display date string (strftime format).</dd> 
<dt><b>--log-command VCS</b></dt> 
<dd>Show the log command used by gource (git,svn,hg,bzr,cvs2cl).</dd> 
<dt><b>--log-format VCS</b></dt> 
<dd>Specify format of the log being read (git,svn,hg,bzr,cvs2cl,custom). Required when reading from STDIN.</dd> 
<dt><b>--git-branch</b></dt> 
<dd>Get the git log of a branch other than the current one.</dd> 
<dt><b>--follow-user USER</b></dt> 
<dd>Have the camera automatically follow a particular user.</dd> 
<dt><b>--highlight-dirs</b></dt> 
<dd>Highlight the names of all directories.</dd> 
<dt><b>--highlight-user USER</b></dt> 
<dd>Highlight the names of a particular user.</dd> 
<dt><b>--highlight-users</b></dt> 
<dd>Highlight the names of all users.</dd> 
<dt><b>--highlight-colour FFFFFF</b></dt> 
<dd>Font colour for highlighted users in hex.</dd> 
<dt><b>--selection-colour FFFFFF</b></dt> 
<dd>Font colour for selected users and files.</dd> 
<dt><b>--filename-colour FFFFFF</b></dt> 
<dd>Font colour for filenames.</dd> 
<dt><b>--dir-colour FFFFFF</b></dt> 
<dd>Font colour for directories.</dd> 
<dt><b>--dir-name-depth DEPTH</b></dt> 
<dd>Draw names of directories down to a specific depth in the tree.</dd> 
<dt><b>--dir-name-position FLOAT</b></dt> 
<dd>Position along edge of the directory name (between 0.1 and 1.0, default is 0.5).</dd> 
<dt><b>--filename-time SECONDS</b></dt> 
<dd>Duration to keep filenames on screen (&gt;= 2.0).</dd> 
<dt><b>--file-extensions</b></dt> 
<dd>Show filename extensions only.</dd> 
<dt><b>--file-extension-fallback</b></dt> 
<dd>Use filename as extension if the extension is missing or empty.</dd> 
<dt><b>--file-filter REGEX</b></dt> 
<dd>Filter out file paths matching the specified regular expression.</dd> 
<dt><b>--file-show-filter REGEX</b></dt> 
<dd>Show only file paths matching the specified regular expression.</dd> 
<dt><b>--user-filter REGEX</b></dt> 
<dd>Filter usernames matching the specified regular expression.</dd> 
<dt><b>--user-show-filter REGEX</b></dt> 
<dd>Show only usernames matching the specified regular expression.</dd> 
<dt><b>--user-image-dir DIRECTORY</b></dt> 
<dd>Directory containing .jpg or .png images of users (eg &quot;Full Name.png&quot;) to use as avatars.</dd> 
<dt><b>--default-user-image IMAGE</b></dt> 
<dd>Path of .jpg to use as the default user image.</dd> 
<dt><b>--fixed-user-size</b></dt> 
<dd>Forces the size of the user image to remain fixed throughout.</dd> 
<dt><b>--colour-images</b></dt> 
<dd>Colourize user images.</dd> 
<dt><b>--crop AXIS</b></dt> 
<dd>Crop view on an axis (vertical,horizontal).</dd> 
<dt><b>--padding FLOAT</b></dt> 
<dd>Camera view padding.</dd> 
<dt><b>--multi-sampling</b></dt> 
<dd>Enable multi-sampling.</dd> 
<dt><b>--no-vsync</b></dt> 
<dd>Disable vsync.</dd> 
<dt><b>--bloom-multiplier FLOAT</b></dt> 
<dd>Adjust the amount of bloom.</dd> 
<dt><b>--bloom-intensity FLOAT</b></dt> 
<dd>Adjust the intensity of the bloom.</dd> 
<dt><b>--max-files NUMBER</b></dt> 
<dd>Set the maximum number of files or 0 for no limit. Excess files will be discarded.</dd> 
<dt><b>--max-file-lag SECONDS</b></dt> 
<dd>Max time files of a commit can take to appear. Use -1 for no limit.</dd> 
<dt><b>--max-user-speed UNITS</b></dt> 
<dd>Max speed users can travel per second.</dd> 
<dt><b>--user-friction SECONDS</b></dt> 
<dd>Time users take to come to a halt.</dd> 
<dt><b>--user-scale SCALE</b></dt> 
<dd>Change scale of user avatars.</dd> 
<dt><b>--camera-mode MODE</b></dt> 
<dd>Camera mode (overview,track).</dd> 
<dt><b>--disable-auto-rotate</b></dt> 
<dd>Disable automatic camera rotation.</dd> 
<dt><b>--disable-input</b></dt> 
<dd>Disable keyboard and mouse input.</dd> 
<dt><b>--hide DISPLAY_ELEMENT</b></dt> 
<dd>Hide one or more display elements from the list below: <p> <br/> bloom - bloom effect <br/> date - current date <br/> dirnames - names of directories <br/> files - file icons <br/> filenames - names of files <br/> mouse - mouse cursor <br/> progress - progress bar widget <br/> root - root directory of the tree <br/> tree - animated tree structure <br/> users - user avatars <br/> usernames - names of users</p> <p>Separate multiple elements with commas (eg &quot;mouse,progress&quot;)</p>  </dd> 
<dt><b>--hash-seed SEED</b></dt> 
<dd>Change the seed of hash function.</dd> 
<dt><b>--caption-file FILE</b></dt> 
<dd>Caption file (see Caption Log Format).</dd> 
<dt><b>--caption-size SIZE</b></dt> 
<dd>Caption size.</dd> 
<dt><b>--caption-colour FFFFFF</b></dt> 
<dd>Caption colour in hex.</dd> 
<dt><b>--caption-duration SECONDS</b></dt> 
<dd>Caption duration.</dd> 
<dt><b>--caption-offset X</b></dt> 
<dd>Caption horizontal offset (0 to centre captions).</dd> 
<dt><b>-o, --output-ppm-stream FILE</b></dt> 
<dd>Output a PPM image stream to a file ('-' for STDOUT). <p>This will automatically hide the progress bar initially and enable 'stop-at-end' unless other behaviour is specified.</p>  </dd> 
<dt><b>-r, --output-framerate FPS</b></dt> 
<dd>Framerate of output (25,30,60). Used with --output-ppm-stream.</dd> 
<dt><b>--output-custom-log FILE</b></dt> 
<dd>Output a custom format log file ('-' for STDOUT).</dd> 
<dt><b>--load-config CONFIG_FILE</b></dt> 
<dd>Load a config file.</dd> 
<dt><b>--save-config CONFIG_FILE</b></dt> 
<dd>Save a config file with the current options.</dd> 
<dt><b>--path PATH</b></dt> 
 
<dt><b>path</b></dt> 
<dd>Either a supported version control directory, a pre-generated log file (see log commands or the custom log format), a Gource conf file or '-' to read STDIN. <p>If path is omitted, gource will attempt to read a log from the current directory.</p>  </dd>
</dl> <h3>Git, Bazaar, Mercurial and SVN Examples</h3>
<p>View the log of the repository in the current path:</p>
<p><i>gource</i></p>
<p>View the log of a project in the specified directory:</p>
<p><i>gource</i> my-project-dir</p>
<p>For large projects, generating a log of the project history may take a long time. For centralized VCS like SVN, generating the log will put load on the central VCS server.</p>
<p>In these cases, you may like to save a copy of the log for later use.</p>
<p>You can generate a log in the VCS specific log format using the --log-command VCS option:</p>
<p>cd my-svn-project `<i>gource</i> --log-command svn` &gt; my-svn-project.log <i>gource</i> my-svn-project.log</p>
<p>You can also have Gource write a copy of the log file in its own format:</p>
<p><i>gource</i> --output-custom-log my-project-custom.log</p>
 <h3>CVS Support</h3>
<p>Use 'cvs2cl' to generate the log and then pass it to Gource:</p>
<p>cvs2cl --chrono --stdout --xml -g-q &gt; my-cvs-project.log gource my-cvs-project.log</p>
 <h3>Custom Log Format</h3>
<p>If you want to use Gource with something other than the supported systems, there is a pipe ('|') delimited custom log format:</p>
<p>timestamp - An ISO 8601 or unix timestamp of when the update occurred. username - The name of the user who made the update. type - Single character for the update type - (A)dded, (M)odified or (D)eleted. file - Path of the file updated. colour - A colour for the file in hex (FFFFFF) format. Optional.</p>
 <h3>Caption Log Format</h3>
<p>Gource can display captions along the timeline by specifying a caption file (using --caption-file) in the pipe ('|') delimited format below:</p>
<p>timestamp - An ISO 8601 or unix timestamp of when to display the caption. caption - The caption</p>
 <h3>Recording Videos</h3>
<p>See the guide on the homepage for examples of recording videos with Gource:</p>
<p>https://github.com/acaudwell/Gource/wiki/Videos</p>
 <h3>More Information</h3>
<p>Visit the Gource homepage for guides and examples of using Gource with various version control systems:</p>
<p>http://gource.io</p>
 <h2>INTERFACE</h2>
<p>The time shown in the top left of the screen is set initially from the first log entry read and is incremented according to the simulation speed (--seconds-per-day).</p>
<p>Pressing SPACE at any time will pause/resume the simulation. While paused you may use the mouse to inspect the detail of individual files and users.</p>
<p>TAB cycles through selecting the current visible users.</p>
<p>The camera mode, either tracking activity or showing the entire code tree, can be toggled using the Middle mouse button.</p>
<p>You can drag the left mouse button to manually control the camera. The right mouse button rotates the view.</p>
<p>Interactive keyboard commands:</p>
<p>(V) Toggle camera mode (C) Displays Gource logo (K) Toggle file extension key (M) Toggle mouse visibility (N) Jump forward in time to next log entry (S) Randomize colours (D) Toggle directory name display mode (F) Toggle file name display mode (U) Toggle user name display mode (G) Toggle display of users (T) Toggle display of directory tree edges (R) Toggle display of root directory edges (&lt;&gt;) Adjust time scale / user avatar movement speed (+-) Adjust simulation speed (Keypad +-) Adjust camera zoom (TAB) Cycle through visible users (F12) Screenshot (Alt+Enter) Fullscreen toggle (ESC) Quit</p> <h2>AUTHOR</h2>
<pre> Written by Andrew Caudwell
 Project Homepage: http://gource.io</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2009 Andrew Caudwell (acaudwell@gmail.com)
 This program is free software; you can redistribute it and/or
 modify it under the terms of the GNU General Public License
 as published by the Free Software Foundation; either version
 3 of the License, or (at your option) any later version.
 This program is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 GNU General Public License for more details.
 You should have received a copy of the GNU General Public License
 along with this program.  If not, see &lt;http://www.gnu.org/licenses/&gt;.</pre> <h2>ACKNOWLEDGEMENTS</h2>
<pre> Catalyst IT (catalyst.net.nz)
 For supporting the development of Gource!</pre>

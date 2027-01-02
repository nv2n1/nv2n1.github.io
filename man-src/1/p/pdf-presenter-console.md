---
title: "pdf-presenter-console(1)"
name: "pdf-presenter-console"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdf-presenter-console/"
description: "pdfpc – PDF presenter console with multi-monitor support"
---

<p>pdfpc – PDF presenter console with multi-monitor support</p>
 <h2>SYNOPSIS</h2>
<pre><code>pdfpc [options] PDF-file</code></pre><h2>DESCRIPTION</h2>
<p>pdfpc is a GTK-based presentation viewer which uses Keynote-like multi-monitor output to provide meta information to the speaker during the presentation. It is able to show a normal presentation window on one screen while showing a more sophisticated overview on the other one, providing information like a picture of the next slide, as well as the time left in the presentation. pdfpc processes PDF documents, which can be created using nearly all modern presentation software.</p>
<p>By default the presenter view appears in the primary monitor and the presentation view in the second monitor (provided you have two monitors).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-B, --list-bindings</b></dt> 
<dd>List action bindings defined</dd> 
<dt><b>-c, --cfg-statement</b><i>=STRING</i></dt> 
<dd>Interpret the string as a pdfpcrc(5) statement. Multiple statements can be given.</dd> 
<dt><b>-C, --time-of-day</b></dt> 
<dd>Display the time of the day</dd> 
<dt><b>-d, --duration</b><i>=N</i></dt> 
<dd>Duration in minutes of the presentation used for timer display. If not given or if a value of 0 is specified, the clock just measures the time in the presentation.</dd> 
<dt><b>-e, --end-time</b><i>=T</i></dt> 
<dd>End time of the presentation. (Format: HH:MM (24h))</dd> 
<dt><b>-f, --note-format</b><i>=FORMAT</i></dt> 
<dd>Enforce format of notes (plain or markdown. Default: markdown)</dd> 
<dt><b>-g, --disable-auto-grouping</b></dt> 
<dd>Disable auto detection of overlay groups. (Default: enabled)</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help</dd> 
<dt><b>-l, --last-minutes</b><i>=N</i></dt> 
<dd>In the old timer mode (see <b>Timer</b> below), defines time in minutes before the end of the talk when the timer changes its color. (Default: 5 minutes)</dd> 
<dt><b>-L, --list-actions</b></dt> 
<dd>List actions supported</dd> 
<dt><b>-M, --list-monitors</b></dt> 
<dd>List monitors known to the operating system</dd> 
<dt><b>-n, --notes</b><i>=P</i></dt> 
<dd>Position of second-screen beamer notes on the PDF page (left, right, top, bottom, or none. Default: none). Note that this disables slide auto-grouping.</dd> 
<dt><b>-N, --no-install</b></dt> 
<dd>Allow for testing pdfpc without proper installation. Icons, configuration files, etc. will be loaded from the source path locations. Mostly intended for developers.</dd> 
<dt><b>-p, --rest-port</b></dt> 
<dd>Port the REST server binds to. (Default: 8088)</dd> 
<dt><b>-P, --page</b></dt> 
<dd>Go to a specific page directly after startup. In case of overlays, the first slide will be displayed.</dd> 
<dt><b>-r, --page-transition</b><i>=TRANSITION</i></dt> 
<dd>Set default page transition. The TRANSITION specification is of the form type[:duration[:angle[:alignment[:direction]]]]. See the <b>Page transitions</b> section for the list of supported types. <b>duration</b> is in seconds and set to 1 by default. The accepted values for <b>angle</b> are 0/90/180/270; <b>alignment</b> can be h[orizontal] of v[ertical] and <b>direction</b> i[nward] or o[utward]. The last three optional settings are meaningless for some of the transition types and can be left empty. Examples: &quot;push&quot;, &quot;dissolve:1.5&quot;, &quot;wipe:1:90&quot;, &quot;split:1::vertical:outward&quot;.</dd> 
<dt><b>-R, --pdfpc-location</b><i>=LOCATION</i></dt> 
<dd>Use custom pdfpc file.</dd> 
<dt><b>-s, --switch-screens</b></dt> 
<dd>Switch the presentation and the presenter screen.</dd> 
<dt><b>-S, --single-screen</b></dt> 
<dd>Force to use only one screen</dd> 
<dt><b>-t, --start-time</b><i>=T</i></dt> 
<dd>Start time of the presentation to be used as a countdown. (Format: HH:MM (24h))</dd> 
<dt><b>-T, --enable-auto-srt-load</b></dt> 
<dd>Try loading video subtitle files automatically. For each video media, pdfpc will append &quot;.srt&quot; to the media URI and attempt to load a subtitle file (in the SRT format) from that location.</dd> 
<dt><b>-V, --enable-rest-server</b></dt> 
<dd>Enable REST server for remote control of pdfpc.</dd> 
<dt><b>-W, --wayland-workaround</b></dt> 
<dd>Enable Wayland-specific workaround. This might fix HiDPI scaling problems.</dd> 
<dt><b>-w, --windowed</b><i>=MODE</i></dt> 
<dd>Run in the given windowed mode (presenter|presentation|both|none). The default mode is &quot;presenter&quot; (only the presentation window is fullscreen).</dd> 
<dt><b>-X, --external-script</b><i>=FILENAME</i></dt> 
<dd>Specify a script to be executed with the 'X' (Shift+x) key during the presentation. The script must be executable but can otherwise be written in any language. The script is called with the following command line arguments: <p>• Name of pdf file <br/> • Total slide count <br/> • Current slide number <br/> • Current user slide number</p> <p>If the script exits with a non-zero return value, whatever the script wrote to stdout is printed in the console. Otherwise nothing is printed.</p> </dd> 
<dt><b>-Z, --size</b></dt> 
<dd>Size of the presentation window in width:height format (forces windowed mode)</dd> 
<dt><b>-1, --presenter-screen</b><i>=MONITOR</i></dt> 
<dd>Monitor to be used for the presenter screen (see the -M option).</dd> 
<dt><b>-2, --presentation-screen</b><i>=MONITOR</i></dt> 
<dd>Monitor to be used for the presentation screen (see the -M option).  </dd>
</dl> <h2>KEYBINDINGS</h2>
<p>These are the default keybindings for pdfpc:</p>
<dl> 
<dt><b>Right cursor key / Down cursor key / Page down / Return / Space / 1st mouse button / Mouse wheel down</b></dt> 
<dd>Go forward one slide</dd> 
<dt><b>Left cursor key / Up cursor key / Page up / Backspace / 3rd mouse button / Mouse wheel up</b></dt> 
<dd>Go back one slide</dd> 
<dt><b>Shift + Page down</b></dt> 
<dd>Go forward one user slide (see <b>Overlays</b> below)</dd> 
<dt><b>Shift + Page up</b></dt> 
<dd>Go back one user slide (see <b>Overlays</b> below)</dd> 
<dt><b>Shift + Right cursor key / 1st mouse button / Mouse wheel down</b></dt> 
<dd>Go forward 10 slides</dd> 
<dt><b>Shift + Left cursor key / 3rd mouse button / Mouse wheel up</b></dt> 
<dd>Go back 10 slides</dd> 
<dt><b>Shift + n</b></dt> 
<dd>Go forward 1 slide irrespectively of its &quot;hidden&quot; attribute</dd> 
<dt><b>Shift + p</b></dt> 
<dd>Go backward 1 slide irrespectively of its &quot;hidden&quot; attribute</dd> 
<dt><b>Home</b></dt> 
<dd>Go to the first slide</dd> 
<dt><b>End</b></dt> 
<dd>Go to the last slide</dd> 
<dt><b>Shift + Backspace / Shift + Space</b></dt> 
<dd>Go back /forward in history.</dd> 
<dt><b>Shift + Home / Shift + End</b></dt> 
<dd>Go to the previous / next slide, skipping over overlays that have already been viewed, but at most one user slide.</dd> 
<dt><b>Tab / 2nd mouse button</b></dt> 
<dd>Overview mode</dd> 
<dt><b>g</b></dt> 
<dd>Input a slide number to jump to</dd> 
<dt><b>m</b></dt> 
<dd>Bookmark the current slide and store it in the <b>.pdfpc</b> file for later usage</dd> 
<dt><b>Shift + m</b></dt> 
<dd>Load the bookmarked slide which was saved with <b>m</b> before</dd> 
<dt><b>t</b></dt> 
<dd>Toggle the toolbox</dd> 
<dt><b>1 / KP_1</b></dt> 
<dd>Switch to the normal mode (pen/eraser and pointer are off)</dd> 
<dt><b>2 / KP_2</b></dt> 
<dd>Switch the pointer mode on</dd> 
<dt><b>3 / KP_3</b></dt> 
<dd>Switch the pen drawing mode on</dd> 
<dt><b>4 / KP_4</b></dt> 
<dd>Switch the eraser drawing mode on</dd> 
<dt><b>5 / KP_5</b></dt> 
<dd>Switch the spotlight mode on</dd> 
<dt><b>Plus / KP_Add / Equal</b></dt> 
<dd>Depending on the current mode, increase font size of notes or pointer size or the size of pen or eraser or spotlight</dd> 
<dt><b>Minus / KP_Subtract</b></dt> 
<dd>Depending on the current mode, decrease font size of notes or pointer size or the size of pen or eraser</dd> 
<dt><b>c</b></dt> 
<dd>Clear the drawing on the current page</dd> 
<dt><b>d</b></dt> 
<dd>Toggle visibility of the drawings; if in the drawing mode (pen/eraser), exit it</dd> 
<dt><b>f</b></dt> 
<dd>Freeze the current presentation display (the presenter display is still fully active)</dd> 
<dt><b>w</b></dt> 
<dd>Toggle between the fullscreen and windowed mode of the presenter screen</dd> 
<dt><b>Shift + a</b></dt> 
<dd>Maximize/unmaximize the current slide view (e.g., to increase accuracy while drawing)</dd> 
<dt><b>b</b></dt> 
<dd>Turn off the presentation view (i.e. fill it with a black color)</dd> 
<dt><b>h</b></dt> 
<dd>Hide the presentation window (i.e. make other windows on the other screen visible)</dd> 
<dt><b>Escape</b></dt> 
<dd>Exit any &quot;special&quot; state (pause, freeze, blank)</dd> 
<dt><b>Ctrl + n</b></dt> 
<dd>Edit notes for the current slide (press Escape to exit this mode)</dd> 
<dt><b>Ctrl + z</b></dt> 
<dd>In drawing and eraser mode, undo the last added stroke or erase curve.</dd> 
<dt><b>Ctrl + y</b></dt> 
<dd>In drawing and eraser mode, redo the last undone stroke or erase curve.</dd> 
<dt><b>s</b></dt> 
<dd>Start timer</dd> 
<dt><b>p</b></dt> 
<dd>Pause/continue timer</dd> 
<dt><b>Shift + t</b></dt> 
<dd>Cycle between the timer view modes (count up/count down/current time), when applicable</dd> 
<dt><b>Ctrl + t</b></dt> 
<dd>Reset timer</dd> 
<dt><b>Ctrl + o</b></dt> 
<dd>Toggle the overlay flag for one particular slide (see <b>Overlays</b> below)</dd> 
<dt><b>Ctrl + h</b></dt> 
<dd>Toggle the hidden attribute for the current slide (see <b>Hidden slides</b> below)</dd> 
<dt><b>Ctrl + e</b></dt> 
<dd>Define end slide</dd> 
<dt><b>Ctrl + r</b></dt> 
<dd>Reload the presentation (e.g., if the PDF file has been updated)</dd> 
<dt><b>Ctrl + q</b></dt> 
<dd>Exit pdfpc</dd> 
<dt><b>?</b></dt> 
<dd>Show a cheat sheet with the keyboard and mouse bindings; press Escape or Return to exit it</dd>
</dl>
<p>Within the overview mode, the following key bindings are used:</p>
<dl> 
<dt><b>Return / 1st mouse button</b></dt> 
<dd>Go to currently selected page (last page of overlay)</dd> 
<dt><b>Shift + Return / Shift + 1st mouse button</b></dt> 
<dd>Go to currently selected page (first page of overlay)</dd> 
<dt><b>Cursor left / Page up</b></dt> 
<dd>Select previous slide</dd> 
<dt><b>Cursor right / Page down</b></dt> 
<dd>Select next slide  </dd>
</dl>
<p>See <b>pdfpcrc</b>(5) if you want to customize the key or mouse bindings. Please note though, that only in the normal mode the mouse bindings are configurable.</p>
 <h2>FEATURES</h2> <h3>Caching / Pre-rendering</h3>
<p>To allow fast changes between the presentation slides, a few consecutive PDF pages (the number is configurable) are pre-rendered and kept in memory. To avoid excessive memory consumption, cached are only slides that took a significant time to render; this threshold is configurable. In order to further reduce memory consumption, the pre-rendered and cached slides are selectively compressed. The compression factor is typically 10-30, however, it takes some CPU time to compress and uncompress, so there is a trade-off. Small images below a certain (configurable) threshold will not be compressed.</p>

<p>Please refer to the <b>pdfpcrc</b>(5) man page for options to fine-tune the caching algorithm.</p>
 <h3>Timer</h3>
<p>If a duration is given (-d option), the timer will show a countdown with the given parameters. If no duration is specified (or if a value of 0 is given to the -d option), the timer will show how much time has been spent. The duration is stored automatically, so you do not need to repeat it for every invocation.</p>
<p>The timer is started if you are navigating away from the first page for the first time. This feature is quite useful as you may want to show the title page of your presentation while people are still entering the room and the presentation has not really begun yet. If you want to start over you can use the 'Ctrl + t' key which will make the presenter reset the timer.</p>
<p>If a duration is given, the timer also provides hints aiding the presenter to judge whether the talk would end on time. There are two modes in which pdfpc can operate. In the old (and the only one available up to, and including pdfpc-4.0.8) mode, at the moment the timer reaches the defined last-minutes value it will change color to indicate your talk is nearing its end, thus mimicking a chairman frantically pantomiming in front of you with five (four, three, ...) fingers up. A drawback of this approach is it is often too late at that moment to alter the presentation pace without ruining to some extent the rest of the talk. On the other hand, the warning indication provides an unnecessary distraction if you have been perfectly conveying the talk and the remaining time is adequate.</p>
<p>Contrary to that, in the new (default) mode, pdfpc tracks your progress continuously, calculating the expected time as (talk_duration)*(current_user_slide_number - 0.5)/(total_number_of_user_slides) and comparing it to the actual wall time since beginning of the talk. If these two numbers differ by more than 60 seconds, the timer changes its color to either orange (indicating you need to speed up) or a blueish one (need to slow down). Once the optimal progress is recovered, the timer becomes white again. In this mode, the last-minutes option (-l) has no effect. The previous behavior can be restored by setting the 'timer-pace-color' option to 'false' in the configuration file, see <b>pdfpcrc(5).</b></p>
<p>In any case as soon as the timer reaches the zero mark (00:00:00), it will turn red and count further down showing a negative time, to provide information on how many minutes you are overtime.</p>
 <h3>Notes</h3>
<p>Textual notes can be displayed for each slide. pdfpc understands the Markdown syntax, which allows for rendering anything from plain text to a very rich formatting, if so desired. A few types of PDF annotations are understood by pdfpc and will be automatically imported and displayed. The PDF annotations can be made using many PDF editors and even viewers; when using LaTeX, the <b>pdfpc</b> package (see below) provides a convenient macro. These &quot;native&quot; PDF notes cannot be edited in pdfpc.</p>
<p>In addition, while in the presentation mode, pressing 'Ctrl + n' will allow you to take or edit notes for the current slide. These notes are stored in the .pdfpc file. The native PDF annotations take precedence over these notes, i.e., if a note exists for a given slide in the .pdfpc file, any PDF annotation on that page will silently override it. While editing a note, the normal keybindings are disabled, e.g., you are not able to change slides. To exit the note editing mode, press the Escape key.</p>
<p>Although mixing the two types of notes is possible, for a given presentation one will likely want to have either only the &quot;native&quot; notes (produced by the same PDF authoring software used for making the slides), or only the &quot;pdfpc&quot; ones. Note that if the PDF presentation changes, the notes stored in the respective .pdfpc file may get out of sync.</p>
<p>pdfpc also supports old-style beamer notes (see the -n option), which are typeset on a half of the &quot;virtual&quot; slide twice as large as the real one. Note that due to a bug in beamer, the auto-grouping feature does not work with such presentations.</p>
 <h3>Overview mode</h3>
<p>Pressing the Tab key enters the overview mode, where thumbnails of the slides are shown in a grid. You can select a slide to jump to with the mouse or with the arrow keys. You can also define overlays and the end slide (see next sections) in this mode. Press Escape to exit the mode without making an change.</p>
 <h3>Overlays</h3>
<p>Many slide preparation systems allow for overlays, i.e. sets of slides that are logically grouped together as a single, changing slide. Examples include enumerations where bullet items are displayed one after another, or rough &quot;animations&quot;, where parts of a picture change from slide to slide. Pdfpc includes facilities for dealing with such overlays.</p>

<p>In this description, we will differentiate between slides (i.e. pages in the PDF document) and &quot;user slides&quot;, that are the logical slides. The standard forward movement command (page down, enter, etc.) moves through one slide at a time, as expected. This means that every step in the overlay is traversed. The backward movement command works differently depending on whether the current and previous slides are part of an overlay:</p>

<dl> 
<dt>•</dt> 
<dd>If the current slide is part of an overlay we just jump to the previous slide. That means that we are in the middle of an overlay and can jump forward and backward through the single steps of it</dd> 
<dt>•</dt> 
<dd>If the current slide is not part of an overlay (or if it is the first one), but the previous slides are, we jump to the previous user slide. This means that when going back in the presentation you do not have to go through every step of the overlay, pdfpc just shows the first slide of each overlay. As one typically goes back in a presentation only when looking for a concrete slide, this is more convenient.  </dd>
</dl>
<p>The Shift + Page up/down key combinations work on the &quot;user slide&quot; basis. You can use them to skip the rest of an overlay or to jump to the previous user slide, ignoring the state of the current slide.</p>

<p>When going through an overlay, two additional previews may be activated in the presenter view, just below the main view, showing the next and the previous slide in an overlay.</p>

<p>Pdfpc tries to find these overlays automatically by looking into the page labels in the PDF file. For LaTeX this works correctly at least with the beamer class and also modifying the page numbers manually (compiling with pdflatex). If your preferred slide-producing method does not work correctly with this detection, you can supply this information using the 'Ctrl + o' key for each slide that is part of an overlay (except the first one!). The page numbering is also adapted. This information is automatically stored.</p>
 <h3>Hidden slides</h3>
<p>When preparing presentation from an existing set of slides, it is sometimes helpful to mark certain slides to be skipped during the talk. The 'Ctrl + h' combination toggles the &quot;hidden&quot; attribute of the current slide, making it essentially invisible. It is still possible to navigate to a hidden slide either in the <b>Overview</b> mode, using the Goto action ('g'), or by hitting 'Shift + n' or 'Shift + p' to switch to the next/previous slide, respectively, ignoring the &quot;hidden&quot; attribute.</p>
 <h3>End slide</h3>
<p>Some people like to have some additional, backup slides after the last slide in the actual presentation. Things like bibliographic references or slides referring to specialized questions are typical examples. Pdfpc lets you define which is the last slide in the actual presentation via the 'Ctrl + e' key. This just changes the progress display in the presenter screen, as to have a better overview of how many slides are left.</p>
 <h3>Page transitions</h3>
<p>Pdfpc supports almost all standard animated PDF page transitions: blinds, box, cover, dissolve, fade, glitter (except the diagonal one), push, split, uncover, and wipe, including various alignments, angles, and directions (where applicable). The transitions are enabled only for sequential (either forward or backward) movement; in the later case, the transition is &quot;inverted&quot;.</p>
<p>Advancing slides automatically is also supported.</p>
 <h3>Movies</h3>
<p>Pdfpc can play back movies included in the PDF file. Movies may be started and stopped by clicking within their area. For the presenter, a progress bar is drawn along the bottom of the movie. This expands when the mouse hovers over it, allowing one to seek by clicking or dragging within the progress bar. Switching slides automatically stops playback, and movies will be reset after leaving and returning to a slide.</p>

<p>Movies may be included in PDF files as &quot;screen annotations&quot;. In LaTeX, such movies may be added to a presentation with the &quot;multimedia&quot; package. Note that the autoplay option is not yet supported.</p>

<p>pdfpc will also play back movies linked from a hyperlink of type &quot;launch&quot;.</p>

<p>See our website ⟨URL: http://pdfpc.github.io/demo/pdfpc-video-example.zip ⟩ for a detailed explanation with examples.</p>
 <h3>Pointer mode</h3>
<p>If needed, it is possible to turn on a pointer which draws a red (by default) dot in the place pointed by mouse cursor on both presenter and presentation screens. It is also possible to increase and decrease the pointer size. Additionally, when the pointer is enabled, it is possible to highlight some area of the current slide using the drag mouse motion. The area outside the selected region will be dimmed. You can zoom in the selected area by pressing 'z'; press 'Escape' to exit the zoom mode. You can highlight another region while zoomed in, but there will be no further action on pressing 'z'. Drawing is also disabled in this mode.</p>
 <h3>Spotlight mode</h3>
<p>Spotlight mode is similar to the pointer mode: a circular area that moves with the mouse and can be adjusted in size, but instead of highlighting the spot by a different color, it shades the background.</p>
 <h3>Drawing mode</h3>
<p>It is possible to turn on a mode which allows drawing over slides with the mouse cursor or a connected tablet. When drawing mode is enabled, drawings can be made on the presenter screen. A separate drawing will be kept in memory for each slide (based on user slide numbers, so consolidating overlay slides). Drawings are presently not saved between sessions.</p>
<p>In the drawing mode, there are two drawing tools, a pen and an eraser. An indicator in the bottom-left corner of the presenter screen will indicate which is active. When in the pen mode, the color and size of the pen will be indicated by the cursor. The pen size can be increased or decreased using hot keys specified in the key bindings. When the eraser tool is active, the size of the cursor indicates the amount to erase.</p>
<p>The color of the pen can be changed through key bindings or using the toolbox.</p>
<p>If you are using a tablet, the pen or eraser tool will be selected based on whether the tablet reports a pen or eraser input device is being used, overriding the normal selection of the drawing tool. Also for pressure-sensitive input devices, the pressure will affect the line width and the eraser size. Both these features can be disabled in the configuration file, if desired.</p>
 <h3>Monitor Plug and Play</h3>
<p>Pdfpc can handle monitor plug and play. E.g. if pdfpc was started before the presentation screen was attached to the computer, pdfpc can create and show the presentation screen after the second screen was attached. This allows the user to rehearse the slides and switch to a normal presentation without having the full setup at the computer in advance.</p>
 <h3>pdfpc files</h3>
<p>Notes, user-defined overlays, and some additional information are stored in a file with extension &quot;pdfpc&quot;. When pdfpc is invoked with a PDF file, it automatically checks for and loads the associated .pdfpc file, if it exists. This means that you normally do not have to deal with this kind of files explicitly.</p>
<p>Beside internal configuration, the following command-line options are saved in the pdfpc file for later usage:</p>

<dl> 
<dt>•</dt> 
<dd>duration</dd> 
<dt>•</dt> 
<dd>end_time</dd> 
<dt>•</dt> 
<dd>last_minutes</dd> 
<dt>•</dt> 
<dd>notes (position)</dd> 
<dt>•</dt> 
<dd>page_transition</dd> 
<dt>•</dt> 
<dd>start_time  </dd>
</dl> <h3>Appearance</h3>
<p>With GTK3 it is possible to modify the appearance of pdfpc. There are two locations where pdfpc is looking for files. The default location is /usr/share/pixmaps/pdfpc/pdfpc.css. It can be copied to $XDG_CONFIG_HOME/pdfpc/pdfpc.css and modified to the user's liking.</p>
<p>The geometry of various views (the current/next etc slide) in the presenter window can be adjusted at run time in the &quot;Customization&quot; mode, which is activated by pressing Shift+c. In this mode, mouse-draggable handles will appear. Exit the customization with Escape.</p>
 <h3>Desktop integration</h3>
<p>Pdfpc provides a DBus interface that appears on the session bus as <i>io.github.pdfpc</i>. Other applications can, in particular, execute any action listed by <b>--list-actions</b>. It is also possible to control pdfpc from the command line (and write shell scripts) using the <b><a href="/docs/linux/man/1-dbus-send/">dbus-send</a></b>(1) utility. For example, to advance to the next slide, run</p>
<p>dbus-send --type=method_call --session --dest=io.github.pdfpc <br/> /io/github/pdfpc io.github.pdfpc.TriggerAction string:next</p>
<p>For actions that require an argument, use <b>TriggerActionArg</b>, e.g.,</p>
<p>dbus-send --type=method_call --session --dest=io.github.pdfpc <br/> /io/github/pdfpc io.github.pdfpc.TriggerActionArg string:switchMode <br/> string:pointer</p>
<p>In addition to <b>TriggerAction*</b>, the pdfpc DBus interface exposes the <b>GetNotes</b> method, three properties (<b>NumberOfOverlays</b>, <b>NumberOfSlides</b>, <b>Url</b>) and two signals (<b>OverlayChange</b> and <b>SlideChange</b>).</p>
 <h3>Remote control</h3>
<p>Pdfpc has a built-in REST server. When enabled (off by default), it allows for controlling presentations over network, e.g., using a mobile device as a smart controller. (This section will be extended with more details when the REST interface sufficiently stabilizes.)</p>

 <h3>LaTeX package</h3>
<p>A tiny LaTeX package is available for pdfpc at CTAN. It provides a convenient way to specify notes and to define certain meta properties of the presentation. For a full documentation, please consult the pdfpc package documentation. You can open it with:</p>

<p>$ texdoc pdfpc</p>
 <h2>BUGS</h2>
<p>Bugs can be reported at our issue tracker ⟨URL: https://github.com/pdfpc/pdfpc/issues ⟩.</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>pdfpc was previously developed by David Vilar ⟨URL: https://github.com/davvil/pdfpc ⟩, which in turn was a fork of Jakob Westhoff's PDF Presenter Console <br/> ⟨URL: https://github.com/jakobwesthoff/Pdf-Presenter-Console ⟩.</p>
 <h2>SEE ALSO</h2>
<p><b>pdfpcrc</b>(5)</p>
<p>There are several other programs with similar functionality.</p>
<p><b><a href="/docs/linux/man/1-impressive/">impressive</a></b>(1) has nice transition effects.</p>
<p><b>hpdfp</b>(1) is the Haskell PDF Presenter ⟨URL: http://michaeldadams.org/projects/haskell-pdf-presenter/ ⟩ program, which packs an amazing level of functionality into not many lines of Haskell.</p>
<p><b>pympress</b>(1) is a little PDF reader written in Python ⟨URL: https://github.com/Cimbali/pympress ⟩ which handles dual screens and beamer notes.</p>
<p><b>dspdfviewer</b>(1) is a specialized Dual-Screen PDF Viewer for latex-beamer ⟨URL: https://github.com/dannyedel/dspdfviewer ⟩ for beamer-produced wide PDF with notes on the right.</p>
<p>Many PDF viewers have full-screen presentation modes, but without dual-monitor preview or notes or a timer. These include <b><a href="/docs/linux/man/1-zathura/">zathura</a></b>(1), <b><a href="/docs/linux/man/1-evince/">evince</a></b>(1), and <b><a href="/docs/linux/man/1-okular/">okular</a></b>(1).</p>

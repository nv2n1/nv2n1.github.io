---
title: "wl-clipboard(1)"
name: "wl-clipboard"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wl-clipboard/"
description: "wl-clipboard – Wayland copy and paste command line utilities"
---

<p>wl-clipboard – Wayland copy and paste command line utilities</p> <h2>SYNOPSIS</h2>
<p>wl-copy [--primary] [--type mime/type] [text...]</p><p>wl-paste [--primary] [--type mime/type]</p><p>Only the most useful options are listed here; see below for the full list.</p><h2>DESCRIPTION</h2>
<p><b>wl-copy</b> copies the given <i>text</i> to the Wayland clipboard. If no <i>text</i> is given, <b>wl-copy</b> copies data from its standard input.</p>
<p><b>wl-paste</b> pastes data from the Wayland clipboard to its standard output.</p>
<p>Although <b>wl-copy</b> and <b>wl-paste</b> are particularly optimized for plain text and other textual content formats, they fully support content of arbitrary MIME types. <b>wl-copy</b> automatically infers the type of the copied content by running <b><a href="/docs/linux/man/1-xdg-mime/">xdg-mime</a></b>(1) on it. <b>wl-paste</b> tries its best to pick a type to paste based on the list of offered MIME types and the extension of the file it's pasting into. If you're not satisfied with the type they pick or don't want to rely on this implicit type inference, you can explicitly specify the type to use with the <b>--type</b> option.</p> <h2>OPTIONS</h2>
<p>To parse options, wl-clipboard uses the <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3) library routines, whose features depend on the C library in use. In particular, it may be possible to specify <b>--</b> as an argument on its own to prevent any further arguments from getting parsed as options (which lets you copy text containing words that start with the <b>-</b> sign), and to shorten long options to their unambiguous prefixes.</p>
<dl> 
<dt><b>-p</b>, <b>--primary</b></dt> 
<dd>Use the &quot;primary&quot; clipboard instead of the regular clipboard.</dd> 
<dt><b>-o</b>, <b>--paste-once</b> (for <b>wl-copy</b>)</dt> 
<dd>Only serve one paste request and then exit. Unless a clipboard manager specifically designed to prevent this is in use, this has the effect of clearing the clipboard after the first paste, which is useful for copying sensitive data such as passwords. Note that this may break pasting into some clients that expect to be able to paste multiple times, in particular pasting into XWayland windows is known to break when this option is used.</dd> 
<dt><b>-f</b>, <b>--foreground</b> (for <b>wl-copy</b>)</dt> 
<dd>By default, <b>wl-copy</b> forks and serves data requests in the background; this option overrides that behavior, causing <b>wl-copy</b> to run in the foreground.</dd> 
<dt><b>-c</b>, <b>--clear</b> (for <b>wl-copy</b>)</dt> 
<dd>Instead of copying anything, clear the clipboard so that nothing is copied.</dd> 
<dt><b>-n</b>, <b>--trim-newline</b> (for <b>wl-copy</b>)</dt> 
<dd>Do not copy the trailing newline character if it is present in the input file.</dd> 
<dt><b>-n</b>, <b>--no-newline</b> (for <b>wl-paste</b>)</dt> 
<dd>Do not append a newline character after the pasted clipboard content. This option is automatically enabled for non-text content types and when using the <b>--watch</b> mode.</dd> 
<dt><b>-t</b><i> mime/type</i>, <b>--type</b><i> mime/type</i></dt> 
<dd>Override the automatically selected MIME type. For <b>wl-copy</b> this option controls which type <b>wl-copy</b> will offer the content as. For <b>wl-paste</b> it controls which of the offered types <b>wl-paste</b> will request the content in. In addition to specific MIME types such as <i>image/png</i>, <b>wl-paste</b> also accepts generic type names such as <i>text</i> and <i>image</i> which make it automatically pick some offered MIME type that matches the given generic name.</dd> 
<dt><b>-s</b><i> seat-name</i>, <b>--seat</b><i> seat-name</i></dt> 
<dd>Specify which seat <b>wl-copy</b> and <b>wl-paste</b> should work with. Wayland natively supports multi-seat configurations where each seat gets its own mouse pointer, keyboard focus, and among other things its own separate clipboard. The name of the default seat is likely <i>default</i> or <i>seat0</i>, and additional seat names normally come from the <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) property <b>ENV{WL_SEAT}</b>. You can view the list of the currently available seats as advertised by the compositor using the <b>weston-info</b>(1) tool. If you don't specify the seat name explicitly, <b>wl-copy</b> and <b>wl-paste</b> will pick a seat arbitrarily. If you are using a single-seat system, there is little reason to use this option.</dd> 
<dt><b>-l</b>, <b>--list-types</b> (for <b>wl-paste</b>)</dt> 
<dd>Instead of pasting the selection, output the list of MIME types it is offered in.</dd> 
<dt><b>-w</b><i> command</i>..., <b>--watch </b><i>command</i>... (for <b>wl-paste</b>)</dt> 
<dd>Instead of pasting once and exiting, continuously watch the clipboard for changes, and run the specified <i>command</i> each time a new selection appears. The spawned process can read the clipboard contents from its standard input. <b>wl-paste</b> also sets the <b>CLIPBOARD_STATE</b> variable in the environment of the spawned processes (see below).</dd>
<dd>This mode requires a compositor that supports the wlroots data-control protocol.</dd></dl>
<dl> 
<dt><b>--sensitive</b> (for <b>wl-copy</b>)</dt> 
<dd>Hint that the data being copied contains passwords, keys, or other sensitive content. Some clipboard managers may react by not persisting the copied data in the clipboard history. This corresponds to <b>CLIPBOARD_STATE=sensitive</b> (see below).</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display the version of wl-clipboard and some short info about its license.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help message listing the available options.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>WAYLAND_DISPLAY</b></dt> 
<dd>Specifies what Wayland server <b>wl-copy</b> and <b>wl-paste</b> should connect to. This is the same environment variable that you pass to other Wayland clients, such as graphical applications, that connect to this Wayland server. It is normally set up automatically by the graphical session and the Wayland compositor. See <b><a href="/docs/linux/man/3-wl_display_connect/">wl_display_connect</a></b>(3) for more details.</dd> 
<dt><b>WAYLAND_DEBUG</b></dt> 
<dd>When set to <b>1</b>, causes the <b>wayland-client</b>(7) library to log every interaction <b>wl-copy</b> and <b>wl-paste</b> make with the Wayland compositor to stderr.</dd> 
<dt><b>CLIPBOARD_STATE</b></dt> 
<dd>Set by <b>wl-paste</b> for the spawned command in <b>--watch</b> mode. Currently the following possible values are <i>defined</i>:</dd>
</dl> <dl> 
<dt>CLIPBOARD_STATE=<b>data</b></dt> 
<dd>Indicates that the clipboard contains data that the spawned command can read from its standard input. This is the most common case.</dd> 
<dt>CLIPBOARD_STATE=<b>nil</b></dt> 
<dd>Indicates that the clipboard is empty. In this case the spawned command's standard input will be attached to <i>/dev/null</i>. Note that this is subtly different from the clipboard containing zero-sized data (which can be achieved, for instance, by running <b>wl-copy &lt; /dev/null</b>).</dd> 
<dt>CLIPBOARD_STATE=<b>clear</b></dt> 
<dd>Indicates that the clipboard is empty because of an explicit clear request, such as after running <b>wl-copy --clear</b>. As for <b>nil</b>, the command's standard input will be attached to <i>/dev/null</i>.</dd> 
<dt>CLIPBOARD_STATE=<b>sensitive</b></dt> 
<dd>Indicates that the clipboard contains sensitive data such as a password or a key. It is probably best to avoid visibly displaying or persistently saving clipboard contents.</dd>
<dd>Any client programs implementing the <b>CLIPBOARD_STATE</b> protocol are encouraged to implement proper support for all the values listed above, as well as to fall back to some sensible behavior if <b>CLIPBOARD_STATE</b> is unset or set to some unrecognized value (this is to leave the design space open for future extensions). However, the currently existing Wayland clipboard protocols don't let wl-clipboard identify the cases where <b>clear</b> and <b>sensitive</b> values should be set. For this reason, currently, wl-clipboard never actually sets <b>CLIPBOARD_STATE</b> to <b>clear</b>, and only sets it to <b>sensitive</b> when it encounters <b>x-kde-passwordManagerHint</b> among the MIME types.</dd> 
 
<dd>The <b>CLIPBOARD_STATE</b> protocol was intentionally designed to not be specific to either wl-clipboard or Wayland; in fact, other clipboard tools are encouraged to implement the same protocol. Currently, the SerenityOS <b><a href="/docs/linux/man/1-paste/">paste</a></b>(1) utility is known to implement the same <b>CLIPBOARD_STATE</b> protocol.</dd></dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/mime.types</i></dt> 
<dd>If present, read by <b>wl-paste</b> to infer the MIME type to paste in based on the file name extension of its standard output.</dd>
</dl> <h2>BUGS</h2>
<p>Unless the Wayland compositor implements the wlroots data-control protocol, wl-clipboard has to resort to using a hack to access the clipboard: it will briefly pop up a tiny transparent surface (window). On some desktop environments (in particular when using tiling window managers), this can cause visual issues such as brief flashing. In some cases the Wayland compositor doesn't give focus to the popup surface, which prevents wl-clipboard from accessing the clipboard and manifests as a hang.</p>
<p>There is currently no way to copy data in multiple MIME types, such as multiple image formats, at the same time. <br/> See &lt;https://github.com/bugaevc/wl-clipboard/issues/71&gt;.</p>
<p>wl-clipboard is not always able to detect that a MIME type is textual, which may break pasting into clients that expect textual formats, not <i>application/something</i>. The workaround, same as for all format inference issues, is to specify the desired MIME type explicitly, such as <b>wl-copy --type</b><i> text/plain</i>.</p>
<p><b>wl-copy --clear</b> and <b>wl-copy --paste-once</b> don't always interact well with clipboard managers that are overeager to preserve clipboard contents.</p>
<p>Applications written using the GTK 3 toolkit copy text with &quot;\r\n&quot; (also known as CR LF) line endings, which takes most other software by surprise. wl-cipboard does nothing to rectify this. The recommended workaround is piping <b>wl-paste</b> output through <b><a href="/docs/linux/man/1-dos2unix/">dos2unix</a></b>(1) when pasting from a GTK 3 application. <br/> See &lt;https://gitlab.gnome.org/GNOME/gtk/-/issues/2307&gt;.</p>
<p>When trying to paste content copied with <b>wl-copy</b>, <b>wl-copy</b> does not check whether the requested MIME type is among those it has offered, and always provides the same data in response.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Copy a simple text message:</dt> 
<dd>$ <b>wl-copy</b><i> Hello world!</i></dd> 
<dt>Copy a message starting with dashes:</dt> 
<dd><b>wl-copy -- </b><i>--long</i></dd> 
<dt>Copy the list of files in <i>~/Downloads</i>:</dt> 
<dd>$ <i>ls ~/Downloads</i><b> | wl-copy</b></dd> 
<dt>Copy an image:</dt> 
<dd>$ <b>wl-copy &lt; </b><i>~/Pictures/photo.png</i></dd> 
<dt>Copy the previous command:</dt> 
<dd>$ <b>wl-copy &quot;!!&quot;</b></dd> 
<dt>Paste to a file, without appending a newline:</dt> 
<dd>$ <b>wl-paste -n &gt; </b><i>clipboard.txt</i></dd> 
<dt>Sort clipboard contents:</dt> 
<dd>$ <b>wl-paste | sort | wl-copy</b></dd> 
<dt>Upload clipboard contents to a pastebin on each change:</dt> 
<dd>$ <b>wl-paste --watch nc </b><i>paste.example.org 5555</i></dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Sergey Bugaev.</p> <h2>REPORTING BUGS</h2>
<p>Report wl-clipboard bugs to &lt;https://github.com/bugaevc/wl-clipboard/issues&gt; <br/> Please make sure to mention which Wayland compositor you are using, and attach <b>WAYLAND_DEBUG=1</b> debugging logs of wl-clipboard.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2026 Sergey Bugaev. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xclip/">xclip</a></b>(1), <b>xsel</b>(1), <b>wl-clipboard-x11</b>(1)</p>

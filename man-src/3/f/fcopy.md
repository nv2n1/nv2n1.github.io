---
title: "fcopy(3)"
name: "fcopy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcopy/"
description: "fcopy – Copy data from one channel to another"
---

<p>fcopy – Copy data from one channel to another</p> <h2>SYNOPSIS</h2>
<p>fcopy inchan outchan ?-size size? ?-command callback?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>fcopy</b> command copies data from one I/O channel, <i>inchan</i> to another I/O channel, <i>outchan</i>. The <b>fcopy</b> command leverages the buffering in the Tcl I/O system to avoid extra copies and to avoid buffering too much data in main memory when copying large files to slow destinations like network sockets.</p>
<p>The <b>fcopy</b> command transfers data from <i>inchan</i> until end of file or <i>size</i> bytes or characters have been transferred; <i>size</i> is in bytes if the two channels are using the same encoding, and is in characters otherwise. If no <b>-size</b> argument is given, then the copy goes until end of file. All the data read from <i>inchan</i> is copied to <i>outchan</i>. Without the <b>-command</b> option, <b>fcopy</b> blocks until the copy is complete and returns the number of bytes or characters (using the same rules as for the <b>-size</b> option) written to <i>outchan</i>.</p>
<p>The <b>-command</b> argument makes <b>fcopy</b> work in the background. In this case it returns immediately and the <i>callback</i> is invoked later when the copy completes. The <i>callback</i> is called with one or two additional arguments that indicates how many bytes were written to <i>outchan</i>. If an error occurred during the background copy, the second argument is the error string associated with the error. With a background copy, it is not necessary to put <i>inchan</i> or <i>outchan</i> into non-blocking mode; the <b>fcopy</b> command takes care of that automatically. However, it is necessary to enter the event loop by using the <b>vwait</b> command or by using Tk.</p>
<p>You are not allowed to do other input operations with <i>inchan</i>, or output operations with <i>outchan</i>, during a background <b>fcopy</b>. The converse is entirely legitimate, as exhibited by the bidirectional fcopy example below.</p>
<p>If either <i>inchan</i> or <i>outchan</i> get closed while the copy is in progress, the current copy is stopped and the command callback is <i>not</i> made. If <i>inchan</i> is closed, then all data already queued for <i>outchan</i> is written out.</p>
<p>Note that <i>inchan</i> can become readable during a background copy. You should turn off any <b>fileevent</b> handlers during a background copy so those handlers do not interfere with the copy. Any wrong-sided I/O attempted (by a <b>fileevent</b> handler or otherwise) will get a “channel busy” error.</p>
<p><b>Fcopy</b> translates end-of-line sequences in <i>inchan</i> and <i>outchan</i> according to the <b>-translation</b> option for these channels. See the manual entry for <b>fconfigure</b> for details on the <b>-translation</b> option. The translations mean that the number of bytes read from <i>inchan</i> can be different than the number of bytes written to <i>outchan</i>. Only the number of bytes written to <i>outchan</i> is reported, either as the return value of a synchronous <b>fcopy</b> or as the argument to the callback for an asynchronous <b>fcopy</b>.</p>
<p><b>Fcopy</b> obeys the encodings and character translations configured for the channels. This means that the incoming characters are converted internally first UTF-8 and then into the encoding of the channel <b>fcopy</b> writes to. See the manual entry for <b>fconfigure</b> for details on the <b>-encoding</b> and <b>-translation</b> options. No conversion is done if both channels are set to encoding “binary” and have matching translations. If only the output channel is set to encoding “binary” the system will write the internal UTF-8 representation of the incoming characters. If only the input channel is set to encoding “binary” the system will assume that the incoming bytes are valid UTF-8 characters and convert them according to the output encoding. The behaviour of the system for bytes which are not valid UTF-8 characters is undefined in this case.</p> <h2>EXAMPLES</h2>
<p>The first example transfers the contents of one channel exactly to another. Note that when copying one file to another, it is better to use <b>file copy</b> which also copies file metadata (e.g. the file access permissions) where possible.</p>
 <pre>fconfigure $in -translation binary
fconfigure $out -translation binary
<b>fcopy</b> $in $out</pre> <p>This second example shows how the callback gets passed the number of bytes transferred. It also uses vwait to put the application into the event loop. Of course, this simplified example could be done without the command callback.</p>
 <pre>proc Cleanup {in out bytes {error {}}} {
    global total
    set total $bytes
    close $in
    close $out
    if {[string length $error] != 0} {
        # error occurred during the copy
    }
}
set in [open $file1]
set out [socket $server $port]
<b>fcopy</b> $in $out -command [list Cleanup $in $out]
vwait total</pre> <p>The third example copies in chunks and tests for end of file in the command callback.</p>
 <pre>proc CopyMore {in out chunk bytes {error {}}} {
    global total done
    incr total $bytes
    if {([string length $error] != 0) || [eof $in]} {
        set done $total
        close $in
        close $out
    } else {
        <b>fcopy</b> $in $out -size $chunk \
                -command [list CopyMore $in $out $chunk]
    }
}
set in [open $file1]
set out [socket $server $port]
set chunk 1024
set total 0
<b>fcopy</b> $in $out -size $chunk \
        -command [list CopyMore $in $out $chunk]
vwait done</pre> <p>The fourth example starts an asynchronous, bidirectional fcopy between two sockets. Those could also be pipes from two [open &quot;|hal 9000&quot; r+] (though their conversation would remain secret to the script, since all four fileevent slots are busy).</p>
 <pre>set flows 2
proc Done {dir args} {
     global flows done
     puts &quot;$dir is over.&quot;
     incr flows -1
     if {$flows&lt;=0} {set done 1}
}
<b>fcopy</b> $sok1 $sok2 -command [list Done UP]
<b>fcopy</b> $sok2 $sok1 -command [list Done DOWN]
vwait done</pre> <h2>SEE ALSO</h2>
<p>eof(3tcl), fblocked(3tcl), fconfigure(3tcl), file(3tcl)</p> <h2>KEYWORDS</h2>
<p>blocking, channel, end of line, end of file, nonblocking, read, translation</p>

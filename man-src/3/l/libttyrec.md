---
title: "libttyrec(3)"
name: "libttyrec"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libttyrec/"
description: "libttyrec – a library for handling ttyrec files"
---

<p>libttyrec – a library for handling ttyrec files</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ttyrec.h&gt;</code></pre><p>Link with -ltty.</p><h2>DESCRIPTION</h2> <h3>Helper stream function:</h3>
<dl> 
<dt><b>int open_stream(int </b><i>fd</i><b>, const char* </b><i>url</i><b>, int </b><i>mode</i><b>, const char **</b><i>error</i><b>);</b></dt> 
<dd>This function opens a stream designated by the <i>url</i>. If the given url ends in &quot;.gz&quot;, &quot;.xz&quot;, &quot;.bz2&quot; or &quot;.zst&quot;), the stream is assumed to be compressed and gets passed through the appropriate [un]packer. If the <i>fd</i> is not -1, it is the descriptor you already opened; if it is -1, the file is opened. The <i>mode</i> can be:</dd>
</dl> <dl> 
<dt>SM_READ</dt> 
 
<dt>SM_WRITE</dt> 
 
<dt>SM_REPREAD</dt> 
 
<dt>SM_APPEND</dt> 

</dl> <p>On error, -1 is returned. If you want the message, pass a non-null pointer <i>error</i>, it will be filled in.</p> <h3>Format encoders:</h3>
<dl> 
<dt><b>const char* ttyrec_w_find_format(const char *</b><i>format</i><b>, const char *</b><i>filename</i><b>, const char *</b><i>fallback</i><b>);</b></dt> 
<dd>This function searches for a format that would fit the <i>filename</i> provided -- that is, abc.ttyrec.gz returns &quot;ttyrec&quot;. If no known extension is found, the function returns whatever you gave as <i>fallback</i>. You can force a <i>format</i> yourself, in this case, it is only validated and if invalid, 0 is returned regardless of the other two arguments.</dd> 
<dt><b>recorder ttyrec_w_open(int </b><i>fd</i><b>, const char *</b><i>format</i><b>, const char *</b><i>filename</i><b>, const struct timeval *</b><i>ts</i><b>);</b></dt> 
<dd>A recorder is opened, writing to the file <i>fd</i>; if it's not given (=-1), the function calls <b>open_stream()</b>. Recording is done in the given <i>format</i>, if not provided, the format is guessed based on the <i>filename</i>. If you provide a timestamp <i>ts</i>, it becomes date of the recording.</dd> 
<dt><b>int ttyrec_w_write(recorder </b><i>r</i><b>, const struct timeval *tm, const char *</b><i>data</i><b>, int </b><i>len</i><b>);</b></dt> 
<dd>A chunk of data of length <i>len</i> is written to recorder <i>r</i>, with timestamp <i>tm</i>. Returns 1 if some sort of write error happened.</dd> 
<dt><b>int ttyrec_w_close(recorder </b><i>r</i><b>);</b></dt> 
<dd>All pending data is flushed, recorder closed and its memory freed. Returns 1 if there's some kind of failure.</dd> 
<dt><b>const char* ttyrec_w_get_format_name(int </b><i>i</i><b>);</b></dt> 
<dd>You can use this function to enumerate known write formats by calling it with <i>i</i> being subsequent numbers starting at 0. An invalid <i>i</i> will return a null pointer.</dd> 
<dt><b>const char* ttyrec_w_get_format_ext(const char *</b><i>format</i><b>);</b></dt> 
<dd>If the given write <i>format</i> is associated with a file extension, it is returned.</dd>
</dl> <h3>Format decoders:</h3>
<dl> 
<dt><b>const char* ttyrec_r_find_format(const char *</b><i>format</i><b>, const char *</b><i>filename</i><b>, const char *</b><i>fallback</i><b>);</b></dt> 
<dd>See the _w_ function, except that read formats are searched instead.</dd> 
<dt><b>const char* ttyrec_r_get_format_name(int </b><i>i</i><b>);</b></dt> 
<dd>ditto</dd> 
<dt><b>const char* ttyrec_r_get_format_ext(const char *</b><i>format</i><b>);</b></dt> 
<dd>ditto</dd> 
<dt><b>int ttyrec_r_play(int </b><i>fd</i><b>, const char *</b><i>format</i><b>, const char *</b><i>filename</i><b>, void (*</b><i>synch_init_wait</i><b>)(const struct timeval *ts, void *</b><i>arg</i><b>), void (*</b><i>synch_wait</i><b>)(const struct timeval *</b><i>delay</i><b>, void *</b><i>arg</i><b>), void (*</b><i>synch_print</i><b>)(const char *</b><i>data</i><b>, int </b><i>len</i><b>, void *</b><i>arg</i><b>), void *</b><i>arg</i><b>);</b></dt> 
<dd>This function decodes the file <i>fd</i> (opening <i>filename</i> if <i>fd</i>=-1). If its contents contain the date of the recording, you'll receive it through the callback <i>synch_init_wait</i>. Between frames, the delay is passed through <i>synch_wait</i>. The actual frame data goes through <i>synch_print</i>. Note that in some formats, two or more consecutive delays or two consecutive frames can happen one after another. If you provide an arbitrary <i>arg</i>, it will be passed to all callbacks. <p>The function doesn't return until the end of input data. Returns 1 on success, 0 on failure.</p> </dd>
</dl> <h3>The following functions deal with in-memory ttyrecs:</h3>
<dl> 
<dt><b>ttyrec ttyrec_init(tty </b><i>vt</i><b>);</b></dt> 
<dd>An empty one is allocated. If a <i>vt</i> is provided, it becomes the screen that the ttyrec is internally played on; otherwise, a blank 80x25 one is allocated. The <i>vt</i> is consumed.</dd> 
<dt><b>ttyrec ttyrec_load(int </b><i>fd</i><b>, const char *</b><i>format</i><b>, const char *</b><i>filename</i><b>, tty </b><i>vt</i><b>);</b></dt> 
<dd>This function will load a ttyrec from the file designated with <i>fd</i>. If it's not open yet (<i>fd</i>=-1), it will be opened with <b>open_stream</b>. The ttyrec is played on the <i>vt</i> you provide -- or on a new 80x25 one.</dd> 
<dt><b>void ttyrec_free(ttyrec </b><i>tr</i><b>);</b></dt> 
<dd>Destroys the in-memory ttyrec, freeing its memory.</dd>
</dl>
<p>You can read the ttyrec's data while it's being read; all functions are thread-safe with regard to reading. The frames are stored in structures like this:</p>
<p>typedef struct { <br/> struct timeval t; <br/> int len; <br/> char *data; } *ttyrec_frame;</p>
<dl> 
<dt><b>ttyrec_frame ttyrec_seek(ttyrec </b><i>tr</i><b>, const struct timeval *</b><i>t</i><b>, tty *</b><i>vt</i><b>);</b></dt> 
<dd>Finds the frame that should be shown at time <i>*t</i>, or the first frame if <i>t</i> is null. If <i>vt</i> is not-null, it will receive a terminal containing the screen at that frame.</dd> 
<dt><b>ttyrec_frame ttyrec_next_frame(ttyrec </b><i>tr</i><b>, ttyrec_frame </b><i>tfv</i><b>);</b></dt> 
<dd>Returns the next frame after frame <i>tfv</i>, or null if <i>tfv</i> was the last.</dd> 
<dt><b>void ttyrec_add_frame(ttyrec </b><i>tr</i><b>, const struct timeval *</b><i>delay</i><b>, const char *</b><i>data</i><b>, int </b><i>len</i><b>);</b></dt> 
<dd>Creates a new frame and appends it to ttyrec <i>tr</i>.</dd> 
<dt><b>int ttyrec_save(ttyrec </b><i>tr</i><b>, int </b><i>fd</i><b>, const char *</b><i>format</i><b>, const char *</b><i>filename</i><b>, const struct timeval *</b><i>selstart</i><b>, const struct timeval *</b><i>selend</i><b>);</b></dt> 
<dd>Exports the ttyrec to a new file. If <i>selstart</i> and/or <i>selend</i> are given, they designate the part that should be exported -- if not, the whole is.</dd>
</dl> <h3><b>struct timeval</b> arithmetics:</h3>
<p>A handful of macros for operating on timeval values:</p>
<dl> 
<dt><b>tadd(t, d)</b></dt> 
<dd>t+=d;</dd> 
<dt><b>tsub(t, d)</b></dt> 
<dd>t-=d;</dd> 
<dt><b>tmul1000(t, m)</b></dt> 
<dd>t*=m/1000;</dd> 
<dt><b>tdiv1000(t, m)</b></dt> 
<dd>t/=m/1000;</dd> 
<dt><b>tcmp(t1, t2)</b></dt> 
<dd>If t1&lt;t2, -1. If t1&gt;t2, +1. 0 otherwise.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libtty</b>(3)</p>

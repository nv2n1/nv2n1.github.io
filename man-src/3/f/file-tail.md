---
title: "File::Tail(3)"
name: "file-tail"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-tail/"
description: "File::Tail – Perl extension for reading from continuously updated files"
---

<p>File::Tail – Perl extension for reading from continuously updated files</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Tail;
  $file=File::Tail-&gt;new("/some/log/file");
  while (defined($line=$file-&gt;read)) {
      print "$line";
  }
  use File::Tail;
  $file=File::Tail-&gt;new(name=&gt;$name, maxinterval=&gt;300, adjustafter=&gt;7);
  while (defined($line=$file-&gt;read)) {
      print "$line";
  }</code></pre><p>OR, you could use tie (additional parameters can be passed with the name, or can be set using $ref):</p><pre><code>  use File::Tail;
  my $ref=tie *FH,"File::Tail",(name=&gt;$name);
  while (&lt;FH&gt;) {
      print "$_";
  }</code></pre><p>Note that the above script will never exit. If there is nothing being written to the file, it will simply block.</p><p>You can find more synopsii in the file logwatch, which is included in the distribution.</p><p>Note: Select functionality was added in version 0.9, and it required some reworking of all routines. ***PLEASE*** let me know if you see anything strange happening.</p><p>You can find two way of using select in the file select_demo which is included in the ditribution.</p><h2>DESCRIPTION</h2>
<p>The primary purpose of File::Tail is reading and analysing log files while they are being written, which is especially useful if you are monitoring the logging process with a tool like Tobias Oetiker's MRTG.</p>
<p>The module tries very hard NOT to &quot;busy-wait&quot; on a file that has little traffic. Any time it reads new data from the file, it counts the number of new lines, and divides that number by the time that passed since data were last written to the file before that. That is considered the average time before new data will be written. When there is no new data to read, &quot;File::Tail&quot; sleeps for that number of seconds. Thereafter, the waiting time is recomputed dynamicaly. Note that &quot;File::Tail&quot; never sleeps for more than the number of seconds set by &quot;maxinterval&quot;.</p>
<p>If the file does not get altered for a while, &quot;File::Tail&quot; gets suspicious and startschecking if the file was truncated, or moved and recreated. If anything like that had happened, &quot;File::Tail&quot; will quietly reopen the file, and continue reading. The only way to affect what happens on reopen is by setting the reset_tail parameter (see below). The effect of this is that the scripts need not be aware when the logfiles were rotated, they will just quietly work on.</p>
<p>Note that the sleep and time used are from Time::HiRes, so this module should do the right thing even if the time to sleep is less than one second.</p>
<p>The logwatch script (also included) demonstrates several ways of calling the methods.</p> <h2>CONSTRUCTOR</h2> <h3>new ([ ARGS ])</h3>
<p>Creates a &quot;File::Tail&quot;. If it has only one parameter, it is assumed to be the filename. If the open fails, the module performs a croak. I am currently looking for a way to set $! and return undef.</p>
<p>You can pass several parameters to new:</p>
<dl> 
<dt>name</dt> 
<dd>This is the name of the file to open. The file will be opened for reading. This must be a regular file, not a pipe or a terminal (i.e. it must be seekable).</dd> 
<dt>maxinterval</dt> 
<dd>The maximum number of seconds (real number) that will be spent sleeping. Default is 60, meaning &quot;File::Tail&quot; will never spend more than sixty seconds without checking the file.</dd> 
<dt>interval</dt> 
<dd>The initial number of seconds (real number) that will be spent sleeping, before the file is first checked. Default is ten seconds, meaning &quot;File::Tail&quot; will sleep for 10 seconds and then determine, how many new lines have appeared in the file.</dd> 
<dt>adjustafter</dt> 
<dd>The number of &quot;times&quot; &quot;File::Tail&quot; waits for the current interval, before adjusting the interval upwards. The default is 10.</dd> 
<dt>resetafter</dt> 
<dd>The number of seconds after last change when &quot;File::Tail&quot; decides the file may have been closed and reopened. The default is adjustafter*maxinterval.</dd> 
<dt>maxbuf</dt> 
<dd>The maximum size of the internal buffer. When File::Tail suddenly found an enormous amount of information in the file (for instance if the retry parameters were set to very infrequent checking and the file was rotated), File::Tail sometimes slurped way too much file into memory. This sets the maximum size of File::Tail's buffer. <p>Default value is 16384 (bytes).</p> <p>A large internal buffer may result in worse performance (as well as increased memory usage), since File::Tail will have to do more work processing the internal buffer.</p> </dd> 
<dt>nowait</dt> 
<dd>Does not block on read, but returns an empty string if there is nothing to read. DO NOT USE THIS unless you know what you are doing. If you are using it in a loop, you probably DON'T know what you are doing. If you want to read tails from multiple files, use select.</dd> 
<dt>ignore_nonexistant</dt> 
<dd>Do not complain if the file doesn't exist when it is first opened or when it is to be reopened. (File may be reopened after resetafter seconds have passed since last data was found.)</dd> 
<dt>tail</dt> 
<dd>When first started, read and return &quot;n&quot; lines from the file. If &quot;n&quot; is zero, start at the end of file. If &quot;n&quot; is negative, return the whole file. <p>Default is 0.</p> </dd> 
<dt>reset_tail</dt> 
<dd>Same as tail, but applies after reset. (i.e. after the file has been automatically closed and reopened). Defaults to -1, i.e. does not skip any information present in the file when it first checks it. <p>Why would you want it otherwise? I've seen files which have been cycled like this:</p>  <pre>  grep -v lastmonth log &gt;newlog
  mv log archive/lastmonth
  mv newlog log
  kill -HUP logger
    </pre> <p>Obviously, if this happens and you have reset_tail set to -1, you will suddenly get a whole bunch of lines - lines you already saw. So in this case, reset_tail should probably be set to a small positive number or even 0.</p> </dd> 
<dt>name_changes</dt> 
<dd>Some logging systems change the name of the file they are writing to, sometimes to include a date, sometimes a sequence number, sometimes other, even more bizarre changes. <p>Instead of trying to implement various clever detection methods, File::Tail will call the code reference defined in name_changes. The code reference should return the string which is the new name of the file to try opening.</p> <p>Note that if the file does not exist, File::Tail will report a fatal error (unless ignore_nonexistant has also been specified).</p> </dd> 
<dt>debug</dt> 
<dd>Set to nonzero if you want to see more about the inner workings of File::Tail. Otherwise not useful.</dd> 
<dt>errmode</dt> 
<dd>Modeled after the methods from Net:Telnet, here you decide how the errors should be handled. The parameter can be a code reference which is called with the error string as a parameter, an array with a code reference as the first parameter and other parameters to be passed to handler subroutine, or one of the words:  <pre> return  - ignore any error (just put error message in errmsg).
 warn    - output the error message but continue
 die     - display error message and exit
    </pre> <p>Default is die.</p> </dd>
</dl> <h2>METHODS</h2> <h3>read</h3>
<p>&quot;read&quot; returns one line from the input file. If there are no lines ready, it blocks until there are.</p> <h3>select</h3>
<p>&quot;select&quot; is intended to enable the programmer to simoultaneously wait for input on normal filehandles and File::Tail filehandles. Of course, you may use it to simply read from more than one File::Tail filehandle at a time.</p>
<p>Basicaly, you call File::Tail::select just as you would normal select, with fields for rbits, wbits and ebits, as well as a timeout, however, you can tack any number of File::Tail objects (not File::Tail filehandles!) to the end.</p>
<p>Usage example:</p>

<pre> foreach (@ARGV) {
     push(@files,File::Tail-&gt;new(name=&gt;&quot;$_&quot;,debug=&gt;$debug));
 }
 while (1) {
   ($nfound,$timeleft,@pending)=
             File::Tail::select(undef,undef,undef,$timeout,@files);
   unless ($nfound) {
     # timeout - do something else here, if you need to
   } else {
     foreach (@pending) {
        print $_-&gt;{&quot;input&quot;}.&quot; (&quot;.localtime(time).&quot;) &quot;.$_-&gt;read;
   }
 }
 #
 # There is a more elaborate example in select_demo in the distribution.
 #
</pre>
<p>When you do this, File::Tail's select emulates normal select, with two exceptions:</p>
<p>a) it will return if there is input on any of the parameters (i.e. normal filehandles) _or_ File::Tails.</p>
<p>b) In addition to &quot;($nfound, $timeleft)&quot;, the return array will also contain a list of File::Tail objects which are ready for reading. $nfound will contain the correct number of filehandles to be read (i.e. both normal and File::Tails).</p>
<p>Once select returns, when you want to determine which File::Tail objects have input ready, you can either use the list of objects select returned, or you can check each individual object with $object-&gt;predict. This returns the amount of time (in fractional seconds) after which the handle expects input. If it returns 0, there is input waiting. There is no guarantee that there will be input waiting after the returned number of seconds has passed. However, File::Tail won't do any I/O on the file until that time has passed. Note that the value of $timeleft may or may not be correct - that depends on the underlying operating system (and it's select), so you're better off NOT relying on it.</p>
<p>Also note, if you are determining which files are ready for input by calling each individual predict, the $nfound value may be invalid, because one or more of File::Tail object may have become ready between the time select has returned and the time when you checked it.</p> <h2>TO BE DONE</h2>
<p>Planned for 1.0: Using $/ instead of \n to separate &quot;lines&quot; (which should make it possible to read wtmp type files). Except that I discovered I have no need for that enhancement If you do, feel free to send me the patches and I'll apply them - if I feel they don't add too much processing time.</p> <h2>AUTHOR</h2>
<p>Matija Grabnar, matija.grabnar@arnes.si</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), tail (1), MRTG (http://ee-staff.ethz.ch/~oetiker/webtools/mrtg/mrtg.html)</p>

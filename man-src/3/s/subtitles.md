---
title: "Subtitles(3)"
name: "subtitles"
section: "3"
letter: "s"
url: "/docs/linux/man/3-subtitles/"
description: "Subtitles – handle video subtitles in various text formats"
---

<p>Subtitles – handle video subtitles in various text formats</p> <h2>DESCRIPTION</h2>
<p>Video files (avi mpeg etc) are sometimes accompanied with subtitles, which are currently very popular as text files. &quot;Subtitles&quot; provides means for simple loading, re-timing, and storing these subtitle files. A command-line tool <i>subs</i> for the same purpose and using &quot;Subtitles&quot; interface is included in the distribution.</p>
<p>The module supports &quot;srt&quot;, &quot;sub&quot;, &quot;smi&quot;, and &quot;mdvd&quot; subtitle formats.</p>
<p>Time values are floats, in seconds with millisecond precision.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Subtitles;
        
        my $sub = Subtitles-&gt;new();
        open F, 'Ichi The Killer.sub' or die "Cannot read:$!";
        die "Cannot load:$@\n" unless $sub-&gt; load(\*F);
        close F;
        # back two minutes
        $sub-&gt; shift( $sub-&gt; parse_time('-02:00')); 
        # re-frame from 25 fps
        $sub-&gt; scale( 23.976 / 25 );
        # or both
        $sub-&gt; transform( -120, 0.96);
        $sub-&gt; transform( -120, 0.96, 0, $sub-&gt; length - 60);
        # split in 2
        my ( $part1, $part2) = $sub-&gt; split( $self-&gt; length / 2);
        # join back with 5-second gap 
        $part1-&gt; join( $part2, 5);
        # save
        open F, "&gt; out.sub" or die "Cannot write:$!\n";
        $part1-&gt; save( \*F);
        close F;
        # report
        print "sub is ", time2str( $sub-&gt; length);</code></pre><h2>API</h2> <h3>Package methods</h3>
<dl> 
<dt>codecs</dt> 
<dd>Returns array of installed codecs.</dd> 
<dt>hms2time HOURS, MINUTES, SECONDS, MILLISECONDS</dt> 
<dd>Combines four parameters into float time in seconds.</dd> 
<dt>time2hms TIME</dt> 
<dd>Splits time into four integers, - hours, minutes, seconds, and milliseconds. If time is less than zero, zero times are returned.</dd> 
<dt>time2shms</dt> 
<dd>Splits time into five integers, - time sign, hours, minutes, seconds, and milliseconds.</dd> 
<dt>time2str TIME</dt> 
<dd>Converts time to a human-readable string.</dd>
</dl> <h3>Object methods</h3>
<dl> 
<dt>clear</dt> 
<dd>Removes all content</dd> 
<dt>codec [ STRING ]</dt> 
<dd>If STRING is not defined, returns currently associated codec. Otherwise, sets the new codec in association. The STRING is the codec's package name, such as &quot;Subtitles::Codec::srt&quot;.</dd> 
<dt>dup [ CLEAR ]</dt> 
<dd>Duplicates object instance in deep-copy fashion. If CLEAR flag is set, timeframes are not copied.</dd> 
<dt>join GUEST, GAP</dt> 
<dd>Adds content of object GUEST at the end of the list of subtitles with GAP in seconds.</dd> 
<dt>length</dt> 
<dd>Returns length of subtitle span.</dd> 
<dt>load FH [ CODEC ]</dt> 
<dd>Reads subtitle content into object. If successful, returns 1; otherwise undef is returned and $@ contains the error. <p>By default, tries to deduce which codec to use; to point the selection explicitly CODEC string is to be used.</p> </dd> 
<dt>lines</dt> 
<dd>Returns number of subtitle cues.</dd> 
<dt>new</dt> 
<dd>Creates a new instance. To force a particular codec, supply &quot;codec&quot; string here.</dd> 
<dt>parse_time STRING</dt> 
<dd>Parses STRING which is either a &quot;[[HH:]MM:]SS[,MSEC]&quot; string or string in a format specific to a codec, for example, number of a frame.</dd> 
<dt>rate FPS</dt> 
<dd>Forces a particluar frame-per-second rate, if a codec can make use of it.</dd> 
<dt>save FH</dt> 
<dd>Writes content of instance into FH file handle, using the associated codec.</dd> 
<dt>scale A</dt> 
<dd>Changes time-scale. If A is 2, the subtitles go off 2 times slower, if 0.5 - two times faster, etc.</dd> 
<dt>shift B</dt> 
<dd>Shifts timings by B seconds. B can be negative.</dd> 
<dt>split TIME</dt> 
<dd>Splits the content of the instance between two newly created instances of the same class, by TIME, and returns these. The both resulting subtitles begin at time 0.</dd> 
<dt>transform A, B [FROM, TO]</dt> 
<dd>Applies linear transformation to the time-scale, such as &quot;u = At + B&quot; where &quot;t&quot; is the original time and &quot;u&quot; is the result. If FROM and TO brackets are set, the changes are applied only to the lines in the timeframe between these.</dd>
</dl> <h2>BUGS</h2>
<p>This is alpha code, more a proof-of-concept rather that anything else, so most surely bugs are lurking.</p>
<p>Anyway: not all subtitle types are recognized. The modules doesn't handle multi-language subtitles.</p> <h2>SEE ALSO</h2>
<p>subs - command-line wrapper for this module</p> <h2>THANKS</h2>
<p>&lt;http://dvd.box.sk/&gt;, &lt;http://subs.2ya.com&gt;.</p> <h2>AUTHOR</h2>
<p>Dmitry Karasik, &lt;dmitry@karasik.eu.org&gt;.</p>

---
title: "Atompub::DateTime(3)"
name: "atompub-datetime"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atompub-datetime/"
description: "Atompub::DateTime – A date and time object for the Atom Publishing Protocol"
---

<p>Atompub::DateTime – A date and time object for the Atom Publishing Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>    # assuming the local timezone is JST (+09:00)
    use Atompub::DateTime qw(datetime);
    $dt = datetime;                                  # current time
    $dt = datetime(DateTime-&gt;new);
    $dt = datetime(1167609600);                      # UTC epoch value
    $dt = datetime('20070101090000');
    $dt = datetime('2007-01-01 09:00:00');
    $dt = datetime('2007-01-01 00:00:00Z');
    $dt = datetime('2007-01-01T09:00:00+09:00');
    $dt = datetime('2007-01-01T00:00:00Z');
    $dt = datetime('Mon, 01 Jan 2007 00:00:00 GMT');
    $dt-&gt;epoch; # 1167609600 (UTC epoch value)
    $dt-&gt;iso;   # 2007-01-01 09:00:00 (in localtime)
    $dt-&gt;isoz;  # 2007-01-01 00:00:00Z
    $dt-&gt;w3c;   # 2007-01-01T09:00:00+09:00
    $dt-&gt;w3cz;  # 2007-01-01T00:00:00Z
    $dt-&gt;str;   # Mon, 01 Jan 2007 00:00:00 GMT
    my $dt2 = datetime($dt); # copy
    $dt == $dt2; # compare
    "$dt"; # $dt-&gt;w3c
    $dt-&gt;dt; # DateTime object</code></pre><h2>METHODS</h2> <h3>Atompub::DateTime-&gt;new([ $str ])</h3>
<p>Returns a datetime object representing the time $str. If the function is called without an argument, it will use the current time.</p> <h3>datetime([ $str ])</h3>
<p>An alias for Atompub::DateTime-&gt;new</p> <h3>$datetime-&gt;epoch</h3>
<p>Returns UTC epoch value.</p>

<pre>    1167609600
</pre> <h3>$datetime-&gt;iso</h3>
<p>Returns a &quot;YYYY-MM-DD hh:mm:ss&quot;-formatted string representing time in the local time zone.</p>

<pre>    2007-01-01 09:00:00
</pre> <h3>$datetime-&gt;isoz</h3>
<p>Returns a &quot;YYYY-MM-DD hh:mm:ssZ&quot;-formatted string representing Universal Time.</p>

<pre>    2007-01-01 00:00:00Z
</pre> <h3>$datetime-&gt;w3c</h3>
<p>Returns a &quot;YYYY-MM-DDThh:mm:ssTZ&quot;-formatted string (W3C DateTime Format) representing time in the local time zone.</p>

<pre>    2007-01-01T09:00:00+09:00
</pre> <h3>$datetime-&gt;w3cz</h3>
<p>Returns a &quot;YYYY-MM-DDThh:mm:ssZ&quot;-formatted string (W3C DateTime Format) representing Universal Time.</p>

<pre>    2007-01-01T00:00:00Z
</pre> <h3>$datetime-&gt;str</h3>
<p>Returns a human readable representation.</p>

<pre>    Mon, 01 Jan 2007 00:00:00 GMT
</pre> <h3>$datetime-&gt;dt</h3>
<p>An accessor for the internal DateTime object.</p> <h3>$datetime-&gt;tz</h3>
<p>An accessor for the internal DateTime::TimeZone object.</p> <h3>$datetime-&gt;fmt</h3>
<p>An accessor for the internal DateTime::Format object.</p> <h2>INTERNAL INTERFACES</h2> <h3>$datetime-&gt;init</h3> <h3>$datetime-&gt;_parse_timestamp</h3> <h2>SEE ALSO</h2>
<p>Atompub</p> <h2>AUTHOR</h2>
<p>Takeru INOUE, &lt;takeru.inoue _ gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Takeru INOUE &quot;&lt;takeru.inoue _ gmail.com&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

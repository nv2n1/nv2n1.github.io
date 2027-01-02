---
title: "Palm::DateTime(3)"
name: "palm-datetime"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palm-datetime/"
description: "Palm::DateTime – Deal with various Palm OS date/time formats"
---

<p>Palm::DateTime – Deal with various Palm OS date/time formats</p> <h2>VERSION</h2>
<p>This document describes version 1.400 of Palm::DateTime, released March 14, 2015 as part of Palm version 1.400.</p> <h2>DESCRIPTION</h2>
<p>Palm::DateTime exports subroutines to convert between various Palm OS date/time formats. All subroutines are exported by default.</p>
<p>Data types:</p>

<pre> secs     - Seconds since the system epoch
 dlptime  - Palm OS DlpDateTimeType (raw)
 datetime - Palm OS DateTimeType (raw)
 palmtime - Decoded date/time (a hashref)
              KEY     VALUES
              second  0-59
              minute  0-59
              hour    0-23
              day     1-31
              month   1-12
              year    4 digits
</pre> <h2>SUBROUTINES</h2> <h3>datetime_to_palmtime</h3>
<pre>  $palmtime = datetime_to_palmtime($datetime)
</pre>
<p>Converts Palm OS DateTimeType to a palmtime hashref. In addition to the usual keys, $palmtime will contain a &quot;wday&quot; field.</p> <h3>dlptime_to_palmtime</h3>
<pre>  $palmtime = dlptime_to_palmtime($dlptime)
</pre>
<p>Converts Palm OS DlpDateTimeType to a palmtime hashref.</p> <h3>dlptime_to_secs</h3>
<pre>  $secs = dlptime_to_secs($dlptime)
</pre>
<p>Converts a Palm OS DlpDateTimeType to epoch time.</p> <h3>palmtime_to_ascii</h3>
<pre>  $string = palmtime_to_secs(\%palmtime)
</pre>
<p>Converts a palmtime hashref to a &quot;YYYYMMDDhhmmss&quot; string (e.g. 20011116200051). %palmtime must contain all standard fields.</p> <h3>palmtime_to_dlptime</h3>
<pre>  $dlptime = palmtime_to_dlptime(\%palmtime)
</pre>
<p>Converts a palmtime hashref to a Palm OS DlpDateTimeType. %palmtime must contain all standard fields.</p> <h3>palmtime_to_iso8601</h3>
<pre>  $string = palmtime_to_iso8601(\%palmtime)
</pre>
<p>Converts a palmtime hashref to a &quot;YYYY-MM-DDThh:mm:ssZ&quot; string (e.g. &quot;2001-11-16T20:00:51Z&quot;). %palmtime must contain all standard fields. GMT timezone (&quot;Z&quot;) is assumed.</p> <h3>palmtime_to_secs</h3>
<pre>  $secs = palmtime_to_secs(\%palmtime)
</pre>
<p>Converts a palmtime hashref to epoch seconds. %palmtime must contain all standard fields.</p> <h3>secs_to_dlptime</h3>
<pre>  $dlptime = secs_to_dlptime($secs)
</pre>
<p>Converts epoch time to a Palm OS DlpDateTimeType.</p> <h3>secs_to_palmtime</h3>
<pre>  $palmtime = secs_to_palmtime($secs)
</pre>
<p>Converts epoch seconds to a palmtime hashref.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Palm::DateTime requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHORS</h2>
<p>Alessandro Zummo &quot;&lt;a.zummo AT towertech.it&gt;&quot;</p>
<p>Currently maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Palm AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Palm&gt;.</p>
<p>You can follow or contribute to p5-Palm's development at &lt;https://github.com/madsen/p5-Palm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Andrew Arensburger &amp; Alessandro Zummo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

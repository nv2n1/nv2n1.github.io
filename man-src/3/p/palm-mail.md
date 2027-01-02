---
title: "Palm::Mail(3)"
name: "palm-mail"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palm-mail/"
description: "Palm::Mail – Handler for Palm OS Mail databases"
---

<p>Palm::Mail – Handler for Palm OS Mail databases</p> <h2>VERSION</h2>
<p>This document describes version 1.400 of Palm::Mail, released March 14, 2015 as part of Palm version 1.400.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Palm::Mail;</code></pre><h2>DESCRIPTION</h2>
<p>The Mail PDB handler is a helper class for the Palm::PDB package. It parses Mail databases.</p> <h3>AppInfo block</h3>
<p>The AppInfo block begins with standard category support. See Palm::StdAppInfo for details.</p>
<p>Other fields include:</p>

<pre>    $pdb-&gt;{appinfo}{sortOrder}
    $pdb-&gt;{appinfo}{unsent}
    $pdb-&gt;{appinfo}{sigOffset}
</pre>
<p>I don't know what these are.</p> <h3>Sort block</h3>
<pre>    $pdb-&gt;{sort}
</pre>
<p>This is a scalar, the raw data of the sort block.</p> <h3>Records</h3>
<pre>    $record = $pdb-&gt;{records}[N]
    $record-&gt;{year}
    $record-&gt;{month}
    $record-&gt;{day}
    $record-&gt;{hour}
    $record-&gt;{minute}
</pre>
<p>The message's timestamp.</p>

<pre>    $record-&gt;{is_read}
</pre>
<p>This is defined and true iff the message has been read.</p>

<pre>    $record-&gt;{has_signature}
</pre>
<p>For outgoing messages, this is defined and true iff the message should have a signature attached. The signature itself is stored in the &quot;Saved Preferences.prc&quot; database, and is of type &quot;mail&quot; with ID 2.</p>

<pre>    $record-&gt;{confirm_read}
</pre>
<p>If this is defined and true, then the sender requests notification when the message has been read.</p>

<pre>    $record-&gt;{confirm_delivery}
</pre>
<p>If this is defined and true, then the sender requests notification when the message has been delivered.</p>

<pre>    $record-&gt;{priority}
</pre>
<p>An integer in the range 0-2, for high, normal, or low priority, respectively.</p>

<pre>    $record-&gt;{addressing}
</pre>
<p>An integer in the range 0-2, indicating the addressing type: To, Cc, or Bcc respectively. I don't know what this means.</p>

<pre>    $record-&gt;{subject}
    $record-&gt;{from}
    $record-&gt;{to}
    $record-&gt;{cc}
    $record-&gt;{bcc}
    $record-&gt;{replyTo}
    $record-&gt;{sentTo}
</pre>
<p>Strings, the various header fields.</p>

<pre>    $record-&gt;{body}
</pre>
<p>A string, the body of the message.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $pdb = new Palm::Mail;
</pre>
<p>Create a new PDB, initialized with the various Palm::Mail fields and an empty record list.</p>
<p>Use this method if you're creating a Mail PDB from scratch.</p> <h3>new_Record</h3>
<pre>  $record = $pdb-&gt;new_Record;
</pre>
<p>Creates a new Mail record, with blank values for all of the fields.</p>
<p>&quot;new_Record&quot; does <b>not</b> add the new record to $pdb. For that, you want &quot;$pdb-&gt;append_Record&quot;.</p>
<p>Note: the time given by the &quot;year&quot;, &quot;month&quot;, &quot;day&quot;, &quot;hour&quot;, and &quot;minute&quot; fields in the new record are initialized to the time when the record was created. They should be reset to the time when the message was sent.</p> <h2>SEE ALSO</h2>
<p>Palm::PDB</p>
<p>Palm::StdAppInfo</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Palm::Mail requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHORS</h2>
<p>Andrew Arensburger &quot;&lt;arensb AT ooblick.com&gt;&quot;</p>
<p>Currently maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Palm AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Palm&gt;.</p>
<p>You can follow or contribute to p5-Palm's development at &lt;https://github.com/madsen/p5-Palm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Andrew Arensburger &amp; Alessandro Zummo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

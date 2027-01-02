---
title: "PostScript::File::Metrics::Loader(3)"
name: "postscript-file-metrics-loader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-postscript-file-metrics-loader/"
description: "PostScript::File::Metrics::Loader – Load metrics for PostScript fonts using Font::AFM"
---

<p>PostScript::File::Metrics::Loader – Load metrics for PostScript fonts using Font::AFM</p> <h2>VERSION</h2>
<p>This document describes version 2.20 of PostScript::File::Metrics::Loader, released October 10, 2015 as part of PostScript-File version 2.23.</p> <h2>DESCRIPTION</h2>
<p>PostScript::File::Metrics::Loader is used by PostScript::File::Metrics when no pre-compiled metrics are available for the requested font or encoding. It uses Font::AFM to read the AFM file and extract metrics from it.</p>
<p>You should not normally need to use this module, since pre-compiled metrics for the standard PostScript fonts are included with this distribution. If you request metrics for a non-standard font, PostScript::File::Metrics will load this module automatically.</p>
<p>If you need metrics for additional fonts, you may want to modify and run <i>examples/generate_metrics.pl</i> to create pre-compiled modules for them.</p> <h2>SUBROUTINES</h2> <h3>get_encoding_vector</h3>
<pre>  PostScript::File::Metrics::Loader::get_encoding_vector($encoding)
</pre>
<p>This returns the encoding vector for $encoding, an arrayref of 256 glyph names.</p> <h3>load</h3>
<pre>  PostScript::File::Metrics::Loader::load($font, \@encodings)
</pre>
<p>This uses Font::AFM to read the metrics for $font, and creates width tables for each of the @encodings. The metrics are stored into the hashes used internally by PostScript::File::Metrics.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Can't find definition for %s&quot;</dt> 
<dd>If this happens, it indicates you found a bug in PostScript::File::Metrics::Loader. Please report it as described under &quot;AUTHOR&quot;.</dd> 
<dt>&quot;Can't find the AFM file for %s&quot;</dt> 
<dd>Font::AFM could not find <i></i><i>%s</i><i>.afm</i> in any of the directories it searched. See &quot;CONFIGURATION AND ENVIRONMENT&quot;.</dd> 
<dt>&quot;Invalid term %s in %s&quot;</dt> 
<dd>This also indicates a bug in PostScript::File. Please report it.</dd> 
<dt>&quot;Unknown encoding %s&quot;</dt> 
<dd>You asked for an encoding that PostScript::File::Metrics doesn't know about.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>PostScript::File::Metrics::Loader requires no configuration files or environment variables.</p>
<p>However, it uses Font::AFM, and unfortunately that's difficult to configure properly (which is why I created PostScript::File::Metrics in the first place). Font::AFM expects to find a file named <i>FontName.afm</i> in one of the directories it searches.</p>
<p>I wound up creating symlinks in <i>/usr/local/lib/afm/</i> (which is one of the default paths that Font::AFM searches if you don't have a &quot;METRICS&quot; environment variable):</p>

<pre> Courier.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/courier/pcrr8a.afm
 Courier-Bold.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/courier/pcrb8a.afm
 Courier-BoldOblique.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/courier/pcrbo8a.afm
 Courier-Oblique.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/courier/pcrro8a.afm
 Helvetica.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/helvetic/phvr8a.afm
 Helvetica-Bold.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/helvetic/phvb8a.afm
 Helvetica-BoldOblique.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/helvetic/phvbo8a.afm
 Helvetica-Oblique.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/helvetic/phvro8a.afm
 Symbol.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/symbol/psyr.afm
 Times-Bold.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/times/ptmb8a.afm
 Times-BoldItalic.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/times/ptmbi8a.afm
 Times-Italic.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/times/ptmri8a.afm
 Times-Roman.afm
   -&gt; /usr/share/texmf-dist/fonts/afm/adobe/times/ptmr8a.afm
</pre>
<p>Paths on your system may vary. I suggest searching for &quot;.afm&quot; files, and then grepping them for &quot;FontName X&quot;, where X is the font you need metrics for.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHOR</h2>
<p>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-PostScript-File AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=PostScript-File&gt;.</p>
<p>You can follow or contribute to PostScript-File's development at &lt;https://github.com/madsen/postscript-file&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Christopher J. Madsen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

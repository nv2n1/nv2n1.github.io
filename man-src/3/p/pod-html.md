---
title: "Pod::Html(3)"
name: "pod-html"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-html/"
description: "Pod::Html – module to convert pod files to HTML"
---

<p>Pod::Html – module to convert pod files to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Html;
    pod2html([options]);</code></pre><h2>DESCRIPTION</h2>
<p>Converts files from pod format (see perlpod) to HTML format. It can automatically generate indexes and cross-references, and it keeps a cache of things it knows how to cross-reference.</p> <h2>FUNCTIONS</h2> <h3>pod2html</h3>
<pre>    pod2html(&quot;pod2html&quot;,
             &quot;--podpath=lib:ext:pod:vms&quot;,
             &quot;--podroot=/usr/src/perl&quot;,
             &quot;--htmlroot=/perl/nmanual&quot;,
             &quot;--recurse&quot;,
             &quot;--infile=foo.pod&quot;,
             &quot;--outfile=/perl/nmanual/foo.html&quot;);
</pre>
<p>pod2html takes the following arguments:</p>
<dl> 
<dt>backlink</dt> 
<dd> <pre>    --backlink
    </pre> <p>Turns every &quot;head1&quot; heading into a link back to the top of the page. By default, no backlinks are generated.</p> </dd> 
<dt>cachedir</dt> 
<dd> <pre>    --cachedir=name
    </pre> <p>Creates the directory cache in the given directory.</p> </dd> 
<dt>css</dt> 
<dd> <pre>    --css=stylesheet
    </pre> <p>Specify the URL of a cascading style sheet. Also disables all HTML/CSS &quot;style&quot; attributes that are output by default (to avoid conflicts).</p> </dd> 
<dt>flush</dt> 
<dd> <pre>    --flush
    </pre> <p>Flushes the directory cache.</p> </dd> 
<dt>header</dt> 
<dd> <pre>    --header
    --noheader
    </pre> <p>Creates header and footer blocks containing the text of the &quot;NAME&quot; section. By default, no headers are generated.</p> </dd> 
<dt>help</dt> 
<dd> <pre>    --help
    </pre> <p>Displays the usage message.</p> </dd> 
<dt>htmldir</dt> 
<dd> <pre>    --htmldir=name
    </pre> <p>Sets the directory to which all cross references in the resulting html file will be relative. Not passing this causes all links to be absolute since this is the value that tells Pod::Html the root of the documentation tree.</p> <p>Do not use this and --htmlroot in the same call to pod2html; they are mutually exclusive.</p> </dd> 
<dt>htmlroot</dt> 
<dd> <pre>    --htmlroot=name
    </pre> <p>Sets the base URL for the HTML files. When cross-references are made, the HTML root is prepended to the URL.</p> <p>Do not use this if relative links are desired: use --htmldir instead.</p> <p>Do not pass both this and --htmldir to pod2html; they are mutually exclusive.</p> </dd> 
<dt>index</dt> 
<dd> <pre>    --index
    --noindex
    </pre> <p>Generate an index at the top of the HTML file. This is the default behaviour.</p> </dd> 
<dt>infile</dt> 
<dd> <pre>    --infile=name
    </pre> <p>Specify the pod file to convert. Input is taken from STDIN if no infile is specified.</p> </dd> 
<dt>outfile</dt> 
<dd> <pre>    --outfile=name
    </pre> <p>Specify the HTML file to create. Output goes to STDOUT if no outfile is specified.</p> </dd> 
<dt>poderrors</dt> 
<dd> <pre>    --poderrors
    --nopoderrors
    </pre> <p>Include a &quot;POD ERRORS&quot; section in the outfile if there were any POD errors in the infile. This section is included by default.</p> </dd> 
<dt>podpath</dt> 
<dd> <pre>    --podpath=name:...:name
    </pre> <p>Specify which subdirectories of the podroot contain pod files whose HTML converted forms can be linked to in cross references.</p> </dd> 
<dt>podroot</dt> 
<dd> <pre>    --podroot=name
    </pre> <p>Specify the base directory for finding library pods. Default is the current working directory.</p> </dd> 
<dt>quiet</dt> 
<dd> <pre>    --quiet
    --noquiet
    </pre> <p>Don't display <i>mostly harmless</i> warning messages. These messages will be displayed by default. But this is not the same as &quot;verbose&quot; mode.</p> </dd> 
<dt>recurse</dt> 
<dd> <pre>    --recurse
    --norecurse
    </pre> <p>Recurse into subdirectories specified in podpath (default behaviour).</p> </dd> 
<dt>title</dt> 
<dd> <pre>    --title=title
    </pre> <p>Specify the title of the resulting HTML file.</p> </dd> 
<dt>verbose</dt> 
<dd> <pre>    --verbose
    --noverbose
    </pre> <p>Display progress messages. By default, they won't be displayed.</p> </dd>
</dl> <h3>Formerly Exported Auxiliary Functions</h3>
<p>Prior to perl-5.36, the following three functions were exported by <i>Pod::Html</i>, either by default or on request:</p>
<ul> <li>htmlify() (by default)</li> <li>anchorify() (upon request)</li> <li>relativize_url() (upon request)</li>
</ul>
<p>The definition and documentation of these functions have been moved to <i>Pod::Html::Util</i>, viewable via &quot;perldoc Pod::Html::Util&quot;.</p>
<p>Beginning with perl-5.38 these functions must be explicitly imported from <i>Pod::Html::Util</i>. Please modify your code as needed.</p> <h2>ENVIRONMENT</h2>
<p>Uses $Config{pod2html} to setup default options.</p> <h2>AUTHOR</h2>
<p>Marc Green, &lt;marcgreen@cpan.org&gt;.</p>
<p>Original version by Tom Christiansen, &lt;tchrist@perl.com&gt;.</p> <h2>SEE ALSO</h2>
<p>perlpod</p> <h2>COPYRIGHT</h2>
<p>This program is distributed under the Artistic License.</p>

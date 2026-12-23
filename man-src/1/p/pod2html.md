---

title: "pod2html(1)"
name: "pod2html"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2html/"
description: "pod2html – convert .pod files to .html files"
---

<p>pod2html – convert .pod files to .html files</p> <h2>SYNOPSIS</h2>
<pre><code>    pod2html --help --htmldir=&lt;name&gt; --htmlroot=&lt;URL&gt;
             --infile=&lt;name&gt; --outfile=&lt;name&gt;
             --podpath=&lt;name&gt;:...:&lt;name&gt; --podroot=&lt;name&gt;
             --cachedir=&lt;name&gt; --flush --recurse --norecurse
             --quiet --noquiet --verbose --noverbose
             --index --noindex --backlink --nobacklink
             --header --noheader --poderrors --nopoderrors
             --css=&lt;URL&gt; --title=&lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Converts files from pod format (see perlpod) to HTML format.</p> <h2>ARGUMENTS</h2>
<p>pod2html takes the following arguments:</p>
<dl> 
<dt>backlink</dt> 
<dd> <pre>  --backlink
  --nobacklink
    </pre> <p>Turn =head1 directives into links pointing to the top of the HTML file. --nobacklink (which is the default behavior) does not create these backlinks.</p> </dd> 
<dt>cachedir</dt> 
<dd> <pre>  --cachedir=name
    </pre> <p>Specify which directory is used for storing cache. Default directory is the current working directory.</p> </dd> 
<dt>css</dt> 
<dd> <pre>  --css=URL
    </pre> <p>Specify the URL of cascading style sheet to link from resulting HTML file. Default is none style sheet.</p> </dd> 
<dt>flush</dt> 
<dd> <pre>  --flush
    </pre> <p>Flush the cache.</p> </dd> 
<dt>header</dt> 
<dd> <pre>  --header
  --noheader
    </pre> <p>Create header and footer blocks containing the text of the &quot;NAME&quot; section. --noheader -- which is the default behavior -- does not create header or footer blocks.</p> </dd> 
<dt>help</dt> 
<dd> <pre>  --help
    </pre> <p>Displays the usage message.</p> </dd> 
<dt>htmldir</dt> 
<dd> <pre>  --htmldir=name
    </pre> <p>Sets the directory to which all cross references in the resulting HTML file will be relative. Not passing this causes all links to be absolute since this is the value that tells Pod::Html the root of the documentation tree.</p> <p>Do not use this and --htmlroot in the same call to pod2html; they are mutually exclusive.</p> </dd> 
<dt>htmlroot</dt> 
<dd> <pre>  --htmlroot=URL
    </pre> <p>Sets the base URL for the HTML files. When cross-references are made, the HTML root is prepended to the URL.</p> <p>Do not use this if relative links are desired: use --htmldir instead.</p> <p>Do not pass both this and --htmldir to pod2html; they are mutually exclusive.</p> </dd> 
<dt>index</dt> 
<dd> <pre>  --index
    </pre> <p>Generate an index at the top of the HTML file (default behaviour).</p> </dd>
</dl> <dl> 
<dt>noindex</dt> 
<dd> <pre>  --noindex
    </pre> <p>Do not generate an index at the top of the HTML file.</p> </dd>
</dl> 
<dl> 
<dt>infile</dt> 
<dd> <pre>  --infile=name
    </pre> <p>Specify the pod file to convert. Input is taken from STDIN if no infile is specified.</p> </dd> 
<dt>outfile</dt> 
<dd> <pre>  --outfile=name
    </pre> <p>Specify the HTML file to create. Output goes to STDOUT if no outfile is specified.</p> </dd> 
<dt>poderrors</dt> 
<dd> <pre>  --poderrors
  --nopoderrors
    </pre> <p>Include a &quot;POD ERRORS&quot; section in the outfile if there were any POD errors in the infile (default behaviour). --nopoderrors does not create this &quot;POD ERRORS&quot; section.</p> </dd> 
<dt>podpath</dt> 
<dd> <pre>  --podpath=name:...:name
    </pre> <p>Specify which subdirectories of the podroot contain pod files whose HTML converted forms can be linked-to in cross-references.</p> </dd> 
<dt>podroot</dt> 
<dd> <pre>  --podroot=name
    </pre> <p>Specify the base directory for finding library pods.</p> </dd> 
<dt>quiet</dt> 
<dd> <pre>  --quiet
  --noquiet
    </pre> <p>Don't display mostly harmless warning messages. --noquiet -- which is the default behavior -- <i>does</i> display these mostly harmless warning messages (but this is not the same as &quot;verbose&quot; mode).</p> </dd> 
<dt>recurse</dt> 
<dd> <pre>  --recurse
  --norecurse
    </pre> <p>Recurse into subdirectories specified in podpath (default behaviour). --norecurse does not recurse into these subdirectories.</p> </dd> 
<dt>title</dt> 
<dd> <pre>  --title=title
    </pre> <p>Specify the title of the resulting HTML file.</p> </dd> 
<dt>verbose</dt> 
<dd> <pre>  --verbose
  --noverbose
    </pre> <p>Display progress messages. --noverbose -- which is the default behavior -- does not display these progress messages.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tom Christiansen, &lt;tchrist@perl.com&gt;.</p> <h2>BUGS</h2>
<p>See Pod::Html for a list of known bugs in the translator.</p> <h2>SEE ALSO</h2>
<p>perlpod, Pod::Html</p> <h2>COPYRIGHT</h2>
<p>This program is distributed under the Artistic License.</p>

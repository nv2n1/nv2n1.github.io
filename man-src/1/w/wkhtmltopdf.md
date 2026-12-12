---

title: "wkhtmltopdf(1)"
name: "wkhtmltopdf"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wkhtmltopdf/"
description: "wkhtmltopdf – html to pdf converter"
---

<p> wkhtmltopdf &#8211; html to pdf converter </p>
<h2>Synopsis</h2>
<p>&nbsp;&nbsp;wkhtmltopdf&nbsp;[GLOBAL OPTION]&#8230;&nbsp;[OBJECT]&#8230;&nbsp;&lt;output file&gt; </p>
<h2>Document objects</h2>
<p> wkhtmltopdf is able to put several objects into the output file, an object is either a single webpage, a cover webpage or a table of contents. The objects are put into the output document in the order they are specified on the command line, options can be specified on a per object basis or in the global options area. Options from the Global Options section can only be placed in the global options area. </p>
<p> A page objects puts the content of a single webpage into the output document. </p>
<p>&nbsp;&nbsp;(page)?&nbsp;&lt;input url/file name&gt;&nbsp;[PAGE OPTION]&#8230; </p>
<p> Options for the page object can be placed in the global options and the page options areas. The applicable options can be found in the Page Options and Headers And Footer Options sections. </p>
<p> A cover objects puts the content of a single webpage into the output document, the page does not appear in the table of contents, and does not have headers and footers. </p>
<p>&nbsp;&nbsp;cover&nbsp;&lt;input url/file name&gt;&nbsp;[PAGE OPTION]&#8230; </p>
<p> All options that can be specified for a page object can also be specified for a cover. </p>
<p> A table of contents object inserts a table of contents into the output document. </p>
<p>&nbsp;&nbsp;toc&nbsp;[TOC OPTION]&#8230; </p>
<p> All options that can be specified for a page object can also be specified for a toc, further more the options from the TOC Options section can also be applied. The table of contents is generated via XSLT which means that it can be styled to look however you want it to look. To get an idea of how to do this you can dump the default xslt document by supplying the &#8211;dump-default-toc-xsl, and the outline it works on by supplying &#8211;dump-outline, see the Outline Options section. </p>
<h2>Description</h2>
<p> Converts one or more HTML pages into a PDF document, <code>not</code> using wkhtmltopdf patched qt. </p>
<h2>Global Options</h2>
<dl>
<dt><code> --collate</code></dt>
<dd> Collate when printing multiple copies</dd>
<dt><code> --no-collate</code></dt>
<dd> Do not collate when printing multiple copies</dd>
<dt><code> --cookie-jar</code> <i>&lt;path&gt;</i></dt>
<dd> Read and write cookies from and to the supplied cookie jar file</dd>
<dt><code> --copies</code> <i>&lt;number&gt;</i></dt>
<dd> Number of copies to print into the pdf file</dd>
<dt><code>-d, --dpi</code> <i>&lt;dpi&gt;</i></dt>
<dd> Change the dpi explicitly (this has no effect on X11 based systems)</dd>
<dt><code>-H, --extended-help</code></dt>
<dd> Display more extensive help, detailing less common command switches</dd>
<dt><code>-g, --grayscale</code></dt>
<dd> PDF will be generated in grayscale</dd>
<dt><code>-h, --help</code></dt>
<dd> Display help</dd>
<dt><code> --htmldoc</code></dt>
<dd> Output program html help</dd>
<dt><code> --license</code></dt>
<dd> Output license information and exit</dd>
<dt><code> --log-level</code> <i>&lt;level&gt;</i></dt>
<dd> Set log level to: none, error, warn or info</dd>
<dt><code>-l, --lowquality</code></dt>
<dd> Generates lower quality pdf/ps. Useful to shrink the result document space</dd>
<dt><code> --manpage</code></dt>
<dd> Output program man page</dd>
<dt><code>-B, --margin-bottom</code> <i>&lt;unitreal&gt;</i></dt>
<dd> Set the page bottom margin</dd>
<dt><code>-L, --margin-left</code> <i>&lt;unitreal&gt;</i></dt>
<dd> Set the page left margin</dd>
<dt><code>-R, --margin-right</code> <i>&lt;unitreal&gt;</i></dt>
<dd> Set the page right margin</dd>
<dt><code>-T, --margin-top</code> <i>&lt;unitreal&gt;</i></dt>
<dd> Set the page top margin</dd>
<dt><code>-O, --orientation</code> <i>&lt;orientation&gt;</i></dt>
<dd> Set orientation to Landscape or Portrait</dd>
<dt><code> --page-height</code> <i>&lt;unitreal&gt;</i></dt>
<dd> Page height</dd>
<dt><code>-s, --page-size</code> <i>&lt;Size&gt;</i></dt>
<dd> Set paper size to: A4, Letter, etc.</dd>
<dt><code> --page-width</code> <i>&lt;unitreal&gt;</i></dt>
<dd> Page width</dd>
<dt><code>-q, --quiet</code></dt>
<dd> Be less verbose, maintained for backwards compatibility; Same as using &#8211;log-level none</dd>
<dt><code> --read-args-from-stdin</code></dt>
<dd> Read command line arguments from stdin</dd>
<dt><code> --readme</code></dt>
<dd> Output program readme</dd>
<dt><code> --title</code> <i>&lt;text&gt;</i></dt>
<dd> The title of the generated pdf file (The title of the first document is used if not specified)</dd>
<dt><code>-V, --version</code></dt>
<dd> Output version information and exit </dd>
</dl>
<h2>Page Options</h2>
<dl>
<dt><code> --allow</code> <i>&lt;path&gt;</i></dt>
<dd> Allow the file or files from the specified folder to be loaded (repeatable)</dd>
<dt><code> --background</code></dt>
<dd> Do print background</dd>
<dt><code> --no-background</code></dt>
<dd> Do not print background</dd>
<dt><code> --bypass-proxy-for</code> <i>&lt;value&gt;</i></dt>
<dd> Bypass proxy for host (repeatable)</dd>
<dt><code> --cache-dir</code> <i>&lt;path&gt;</i></dt>
<dd> Web cache directory</dd>
<dt><code> --checkbox-checked-svg</code> <i>&lt;path&gt;</i></dt>
<dd> Use this SVG file when rendering checked checkboxes</dd>
<dt><code> --checkbox-svg</code> <i>&lt;path&gt;</i></dt>
<dd> Use this SVG file when rendering unchecked checkboxes</dd>
<dt><code> --cookie</code> <i>&lt;name&gt;</i> <i>&lt;value&gt;</i></dt>
<dd> Set an additional cookie (repeatable), value should be url encoded.</dd>
<dt><code> --custom-header</code> <i>&lt;name&gt;</i> <i>&lt;value&gt;</i></dt>
<dd> Set an additional HTTP header (repeatable)</dd>
<dt><code> --custom-header-propagation</code></dt>
<dd> Add HTTP headers specified by &#8211;custom-header for each resource request.</dd>
<dt><code> --no-custom-header-propagation</code></dt>
<dd> Do not add HTTP headers specified by &#8211;custom-header for each resource request.</dd>
<dt><code> --debug-javascript</code></dt>
<dd> Show javascript debugging output</dd>
<dt><code> --no-debug-javascript</code></dt>
<dd> Do not show javascript debugging output</dd>
<dt><code> --encoding</code> <i>&lt;encoding&gt;</i></dt>
<dd> Set the default text encoding, for input</dd>
<dt><code> --images</code></dt>
<dd> Do load or print images</dd>
<dt><code> --no-images</code></dt>
<dd> Do not load or print images</dd>
<dt><code>-n, --disable-javascript</code></dt>
<dd> Do not allow web pages to run javascript</dd>
<dt><code> --enable-javascript</code></dt>
<dd> Do allow web pages to run javascript</dd>
<dt><code> --javascript-delay</code> <i>&lt;msec&gt;</i></dt>
<dd> Wait some milliseconds for javascript finish</dd>
<dt><code> --load-error-handling</code> <i>&lt;handler&gt;</i></dt>
<dd> Specify how to handle pages that fail to load: abort, ignore or skip</dd>
<dt><code> --load-media-error-handling</code> <i>&lt;handler&gt;</i></dt>
<dd> Specify how to handle media files that fail to load: abort, ignore or skip</dd>
<dt><code> --disable-local-file-access</code></dt>
<dd> Do not allowed conversion of a local file to read in other local files, unless explicitly allowed with &#8211;allow</dd>
<dt><code> --enable-local-file-access</code></dt>
<dd> Allowed conversion of a local file to read in other local files.</dd>
<dt><code> --minimum-font-size</code> <i>&lt;int&gt;</i></dt>
<dd> Minimum font size</dd>
<dt><code> --page-offset</code> <i>&lt;offset&gt;</i></dt>
<dd> Set the starting page number</dd>
<dt><code> --password</code> <i>&lt;password&gt;</i></dt>
<dd> HTTP Authentication password</dd>
<dt><code> --disable-plugins</code></dt>
<dd> Disable installed plugins</dd>
<dt><code> --enable-plugins</code></dt>
<dd> Enable installed plugins (plugins will likely not work)</dd>
<dt><code> --post</code> <i>&lt;name&gt;</i> <i>&lt;value&gt;</i></dt>
<dd> Add an additional post field (repeatable)</dd>
<dt><code> --post-file</code> <i>&lt;name&gt;</i> <i>&lt;path&gt;</i></dt>
<dd> Post an additional file (repeatable)</dd>
<dt><code>-p, --proxy</code> <i>&lt;proxy&gt;</i></dt>
<dd> Use a proxy</dd>
<dt><code> --proxy-hostname-lookup</code></dt>
<dd> Use the proxy for resolving hostnames</dd>
<dt><code> --radiobutton-checked-svg</code> <i>&lt;path&gt;</i></dt>
<dd> Use this SVG file when rendering checked radiobuttons</dd>
<dt><code> --radiobutton-svg</code> <i>&lt;path&gt;</i></dt>
<dd> Use this SVG file when rendering unchecked radiobuttons</dd>
<dt><code> --run-script</code> <i>&lt;js&gt;</i></dt>
<dd> Run this additional javascript after the page is done loading (repeatable)</dd>
<dt><code> --ssl-crt-path</code> <i>&lt;path&gt;</i></dt>
<dd> Path to the ssl client cert public key in OpenSSL PEM format, optionally followed by intermediate ca and trusted certs</dd>
<dt><code> --ssl-key-password</code> <i>&lt;password&gt;</i></dt>
<dd> Password to ssl client cert private key</dd>
<dt><code> --ssl-key-path</code> <i>&lt;path&gt;</i></dt>
<dd> Path to ssl client cert private key in OpenSSL PEM format</dd>
<dt><code> --stop-slow-scripts</code></dt>
<dd> Stop slow running javascripts</dd>
<dt><code> --no-stop-slow-scripts</code></dt>
<dd> Do not Stop slow running javascripts</dd>
<dt><code> --user-style-sheet</code> <i>&lt;path&gt;</i></dt>
<dd> Specify a user style sheet, to load with every page</dd>
<dt><code> --username</code> <i>&lt;username&gt;</i></dt>
<dd> HTTP Authentication username</dd>
<dt><code> --window-status</code> <i>&lt;windowStatus&gt;</i></dt>
<dd> Wait until window.status is equal to this string before rendering page</dd>
<dt><code> --zoom</code> <i>&lt;float&gt;</i></dt>
<dd> Use this zoom factor </dd>
</dl>
<h2>Specifying A Proxy</h2>
<p> By default proxy information will be read from the environment variables: proxy, all_proxy and http_proxy, proxy options can also by specified with the -p switch </p>
<p>&nbsp;&nbsp;&lt;type&gt;&nbsp;:=&nbsp;&quot;http://&quot;&nbsp;|&nbsp;&quot;socks5://&quot;<br/>
&nbsp;&nbsp;&lt;serif&gt;&nbsp;:=&nbsp;&lt;username&gt;&nbsp;(&quot;:&quot;&nbsp;&lt;password&gt;)?&nbsp;&quot;@&quot;<br/>
&nbsp;&nbsp;&lt;proxy&gt;&nbsp;:=&nbsp;&quot;None&quot;&nbsp;|&nbsp;&lt;type&gt;?&nbsp;&lt;string&gt;?&nbsp;&lt;host&gt;&nbsp;(&quot;:&quot;&nbsp;&lt;port&gt;)? </p>
<p> Here are some examples (In case you are unfamiliar with the BNF): </p>
<p>&nbsp;&nbsp;<a rel="nofollow" href="http://user:password@myproxyserver:8080">http://user:password@myproxyserver:8080</a><br/>
&nbsp;&nbsp;socks5://myproxyserver<br/>
&nbsp;&nbsp;None </p>
<h2>Reduced Functionality</h2>
<p> This version of wkhtmltopdf has been compiled against a version of QT without the wkhtmltopdf patches. Therefore some features are missing, if you need these features please use the static version. </p>
<p> Currently the list of features only supported with patch QT includes: </p>
<p>&nbsp;*&nbsp;Printing more than one HTML document into a PDF file.<br/>
&nbsp;*&nbsp;Running without an X11 server.<br/>
&nbsp;*&nbsp;Adding a document outline to the PDF file.<br/>
&nbsp;*&nbsp;Adding headers and footers to the PDF file.<br/>
&nbsp;*&nbsp;Generating a table of contents.<br/>
&nbsp;*&nbsp;Adding links in the generated PDF file.<br/>
&nbsp;*&nbsp;Printing using the screen media-type.<br/>
&nbsp;*&nbsp;Disabling the smart shrink feature of WebKit. </p>
<h2>Page sizes</h2>
<p> The default page size of the rendered document is A4, but by using the &#8211;page-size option this can be changed to almost anything else, such as: A3, Letter and Legal. For a full list of supported pages sizes please see &lt;<a rel="nofollow" href="https://qt-project.org/doc/qt-4.8/qprinter.html#PaperSize-enum">https://qt-project.org/doc/qt-4.8/qprinter.html#PaperSize-enum</a>&gt;. </p>
<p> For a more fine grained control over the page size the &#8211;page-height and &#8211;page-width options may be used </p>
<h2>Reading arguments from stdin</h2>
<p> If you need to convert a lot of pages in a batch, and you feel that wkhtmltopdf is a bit too slow to start up, then you should try &#8211;read-args-from-stdin, </p>
<p> When &#8211;read-args-from-stdin each line of input sent to wkhtmltopdf on stdin will act as a separate invocation of wkhtmltopdf, with the arguments specified on the given line combined with the arguments given to wkhtmltopdf </p>
<p> For example one could do the following: </p>
<p>&nbsp;&nbsp;echo&nbsp;&quot;<a rel="nofollow" href="https://qt-project.org/doc/qt-4.8/qapplication.html">https://qt-project.org/doc/qt-4.8/qapplication.html</a>&nbsp;qapplication.pdf&quot;&nbsp;&gt;&gt;&nbsp;cmds<br/>
&nbsp;&nbsp;echo&nbsp;&quot;cover google.com&nbsp;<a rel="nofollow" href="https://en.wikipedia.org/wiki/Qt_(software)">https://en.wikipedia.org/wiki/Qt_(software)</a>&nbsp;qt.pdf&quot;&nbsp;&gt;&gt;&nbsp;cmds<br/>
&nbsp;&nbsp;wkhtmltopdf &#8211;read-args-from-stdin &#8211;book&nbsp;&lt;&nbsp;cmds </p>
<h2>Page Breaking</h2>
<p> The current page breaking algorithm of WebKit leaves much to be desired. Basically WebKit will render everything into one long page, and then cut it up into pages. This means that if you have two columns of text where one is vertically shifted by half a line. Then WebKit will cut a line into to pieces display the top half on one page. And the bottom half on another page. It will also break image in two and so on. If you are using the patched version of QT you can use the CSS page-break-inside property to remedy this somewhat. There is no easy solution to this problem, until this is solved try organizing your HTML documents such that it contains many lines on which pages can be cut cleanly. </p>
<h2>Contact</h2>
<p> If you experience bugs or want to request new features please visit &lt;<a rel="nofollow" href="https://wkhtmltopdf.org/support.html">https://wkhtmltopdf.org/support.html</a>&gt; </p>
<h2>Authors</h2>
<p>&nbsp;&nbsp;<br/>
&nbsp;&nbsp;Jakob Truelsen&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;antialize [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Ashish Kulkarni&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;ashish [at] kulkarni.dev&gt;<br/>
&nbsp;&nbsp;Jan Habermann&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;jan [at] habermann24.com&gt;<br/>
&nbsp;&nbsp;Pablo Ruiz García&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;pablo.ruiz [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Trevor North&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;trevor [at] blubolt.com&gt;<br/>
&nbsp;&nbsp;Nate Pinchot&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;nate.pinchot [at] gmail.com&gt;<br/>
&nbsp;&nbsp;pussbb&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;pussbb [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Aaron Stone&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;aaron [at] serendipity.cx&gt;<br/>
&nbsp;&nbsp;Patrick Widauer&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;@a-ctor<br/>
&nbsp;&nbsp;Peter van der Tak&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;pta [at] ibuildgreen.eu&gt;<br/>
&nbsp;&nbsp;Benjamin Sinkula&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;bsinky [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Kasper F. Brandt&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;poizan [at] poizan.dk&gt;<br/>
&nbsp;&nbsp;Michael Nitze&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;michael.nitze [at] online.de&gt;<br/>
&nbsp;&nbsp;Rok Dvojmoc&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;rok.dvojmoc [at] gmail.com&gt;<br/>
&nbsp;&nbsp;theirix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;theirix [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Tomsgu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;tomasjakll [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Artem Butusov&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;art.sormy [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Christian Sciberras&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;uuf6429 [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Daniel M. Lambea&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;dmlambea [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Douglas Bagnall&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;douglas [at] paradise.net.nz&gt;<br/>
&nbsp;&nbsp;peterrehm&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;peter.rehm [at] renvest.de&gt;<br/>
&nbsp;&nbsp;Renan Gonçalves&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;renan.saddam [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Ruslan Grabovoy&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;kudgo.test [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Sander Kleykens&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;sander.kleykens [at] avnu.be&gt;<br/>
&nbsp;&nbsp;Adam Thorsen&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;adam.thorsen [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Albin Kerouanton&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;albin.kerouanton [at] knplabs.com&gt;<br/>
&nbsp;&nbsp;Alejandro Dubrovsky&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;alito [at] organicrobot.com&gt;<br/>
&nbsp;&nbsp;Arthur Cinader&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;@acinader<br/>
&nbsp;&nbsp;Benoit Garret&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;benoit.garret [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Bill Kuker&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;bkuker [at] billkuker.com&gt;<br/>
&nbsp;&nbsp;cptjazz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;alexander [at] jesner.eu&gt;<br/>
&nbsp;&nbsp;daigot&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;daigot [at] rayze.com&gt;<br/>
&nbsp;&nbsp;Destan Sarpkaya&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;@destan<br/>
&nbsp;&nbsp;Duncan Smart&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;duncan.smart [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Emil Lerch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;emil [at] lerch.org&gt;<br/>
&nbsp;&nbsp;Erik Hyrkas&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;erik.hyrkas [at] thomsonreuters.com&gt;<br/>
&nbsp;&nbsp;Erling Linde&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;erlingwl [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Fábio C. Barrionuevo da Luz&nbsp;&lt;bnafta [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Fr33m1nd&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;lukion [at] gmx.de&gt;<br/>
&nbsp;&nbsp;Frank Groeneveld&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;frank [at] frankgroeneveld.nl&gt;<br/>
&nbsp;&nbsp;Immanuel Häussermann&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;haeussermann [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Jake Petroules&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;jake.petroules [at] petroules.com&gt;<br/>
&nbsp;&nbsp;James Macdonald&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;james [at] kingfisher-systems.co.uk&gt;<br/>
&nbsp;&nbsp;Jason Smith&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;JasonParallel [at] gmail.com&gt;<br/>
&nbsp;&nbsp;John Muccigrosso&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;@Jmuccigr<br/>
&nbsp;&nbsp;Julien Le Goff&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;julego [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Kay Lukas&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;kay.lukas [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Kurt Revis&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;krevis [at] snoize.com&gt;<br/>
&nbsp;&nbsp;laura&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;@holamon<br/>
&nbsp;&nbsp;Marc Laporte&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;marc [at] laporte.name&gt;<br/>
&nbsp;&nbsp;Matthew M. Boedicker&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;matthewm [at] boedicker.org&gt;<br/>
&nbsp;&nbsp;Matthieu Bontemps&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;matthieu.bontemps [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Max Sikstrom&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;max.sikstrom [at] op5.com&gt;<br/>
&nbsp;&nbsp;Nolan Neustaeter&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;github [at] noolan.ca&gt;<br/>
&nbsp;&nbsp;Oleg Kostyuk&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;cub.uanic [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Pankaj Jangid&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;pankaj.jangid [at] gmail.com&gt;<br/>
&nbsp;&nbsp;robinbetts&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;robinbetts [at] yahoo.com&gt;<br/>
&nbsp;&nbsp;Sem&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;spam [at] esemi.ru&gt;<br/>
&nbsp;&nbsp;Stefan Weil&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;sw [at] weilnetz.de&gt;<br/>
&nbsp;&nbsp;Stephen Kennedy&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;sk4425 [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Steve Shreeve&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;steve.shreeve [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Sven Nierlein&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;sven [at] nierlein.org&gt;<br/>
&nbsp;&nbsp;Tobin Juday&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;tobinibot [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Todd Fisher&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;todd.fisher [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Костадин&nbsp;Дамянов&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;maxmight [at] gmail.com&gt;<br/>
&nbsp;&nbsp;Emmanuel Bouthenot&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;kolter [at] openics.org&gt;<br/>
&nbsp;&nbsp;Rami&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;@icnocop<br/>
&nbsp;&nbsp;Khodeir-hubdoc&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;@Khodeir-hubdoc<br/>
&nbsp;&nbsp;Jonathan Jefferies&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;@jjok<br/>
&nbsp;&nbsp;Joe Ayers&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;joseph.ayers [at] crunchydata.com&gt;<br/>
&nbsp;&nbsp;Jeffrey Cafferata&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;jeffrey [at] jcid.nl&gt;<br/>
&nbsp;&nbsp;rainabba<br/>
&nbsp;&nbsp;Mehdi Abbad<br/>
&nbsp;&nbsp;Lyes Amazouz<br/>
&nbsp;&nbsp;Pascal Bach<br/>
&nbsp;&nbsp;Mário Silva </p>

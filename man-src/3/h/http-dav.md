---
title: "HTTP::DAV(3)"
name: "http-dav"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-dav/"
description: "HTTP::DAV – A WebDAV client library for Perl5"
---

<p>HTTP::DAV – A WebDAV client library for Perl5</p> <h2>SYNOPSIS</h2>
<pre><code>   # DAV script that connects to a webserver, safely makes 
   # a new directory and uploads all html files in 
   # the /tmp directory.
   use HTTP::DAV;
  
   $d = HTTP::DAV-&gt;new();
   $url = "http://host.org:8080/dav/";
 
   $d-&gt;credentials(
      -user  =&gt; "pcollins",
      -pass  =&gt; "mypass", 
      -url   =&gt; $url,
      -realm =&gt; "DAV Realm"
   );
 
   $d-&gt;open( -url =&gt; $url )
      or die("Couldn't open $url: " .$d-&gt;message . "\n");
 
   # Make a null lock on newdir
   $d-&gt;lock( -url =&gt; "$url/newdir", -timeout =&gt; "10m" ) 
      or die "Won't put unless I can lock for 10 minutes\n";
   # Make a new directory
   $d-&gt;mkcol( -url =&gt; "$url/newdir" )
      or die "Couldn't make newdir at $url\n";
  
   # Upload multiple files to newdir.
   if ( $d-&gt;put( -local =&gt; "/tmp/*.html", -url =&gt; $url ) ) {
      print "successfully uploaded multiple files to $url\n";
   } else {
      print "put failed: " . $d-&gt;message . "\n";
   }
  
   $d-&gt;unlock( -url =&gt; $url );</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::DAV is a Perl API for interacting with and modifying content on webservers using the WebDAV protocol. Now you can LOCK, DELETE and PUT files and much more on a DAV-enabled webserver.</p>
<p>HTTP::DAV is part of the PerlDAV project hosted at http://www.webdav.org/perldav/ and has the following features:</p>
<ul> <li>Full RFC2518 method support. OPTIONS, TRACE, GET, HEAD, DELETE, PUT, COPY, MOVE, PROPFIND, PROPPATCH, LOCK, UNLOCK.</li> <li>A fully object-oriented API.</li> <li>Recursive GET and PUT for site backups and other scripted transfers.</li> <li>Transparent lock handling when performing LOCK/COPY/UNLOCK sequences.</li> <li>http and https support (https requires the Crypt::SSLeay library). See INSTALLATION.</li> <li>Basic AND Digest authentication support (Digest auth requires the MD5 library). See INSTALLATION.</li> <li>&quot;dave&quot;, a fully-functional ftp-style interface written on top of the HTTP::DAV API and bundled by default with the HTTP::DAV library. (If you've already installed HTTP::DAV, then dave will also have been installed (probably into /usr/local/bin). You can see it's man page by typing &quot;perldoc dave&quot; or going to http://www.webdav.org/perldav/dave/.</li> <li>It is built on top of the popular LWP (Library for WWW access in Perl). This means that HTTP::DAV inherits proxy support, redirect handling, basic (and digest) authorization and many other HTTP operations. See &quot;LWP&quot; for more information.</li> <li>Popular server support. HTTP::DAV has been tested against the following servers: mod_dav, IIS5, Xythos webfile server and mydocsonline. The library is growing an impressive interoperability suite which also serves as useful &quot;sample scripts&quot;. See &quot;make test&quot; and t/*.</li>
</ul>
<p>&quot;HTTP::DAV&quot; essentially has two API's, one which is accessed through this module directly (HTTP::DAV) and is a simple abstraction to the rest of the HTTP::DAV::* Classes. The other interface consists of the HTTP::DAV::* classes which if required allow you to get &quot;down and dirty&quot; with your DAV and HTTP interactions.</p>
<p>The methods provided in &quot;HTTP::DAV&quot; should do most of what you want. If, however, you need more control over the client's operations or need more info about the server's responses then you will need to understand the rest of the HTTP::DAV::* interfaces. A good place to start is with the &quot;HTTP::DAV::Resource&quot; and &quot;HTTP::DAV::Response&quot; documentation.</p> <h2>METHODS</h2> <h3>METHOD CALLING: Named vs Unnamed parameters</h3>
<p>You can pass parameters to &quot;HTTP::DAV&quot; methods in one of two ways: named or unnamed.</p>
<p>Named parameters provides for a simpler/easier to use interface. A named interface affords more readability and allows the developer to ignore a specific order on the parameters. (named parameters are also case insensitive)</p>
<p>Each argument name is preceded by a dash. Neither case nor order matters in the argument list. -url, -Url, and -URL are all acceptable. In fact, only the first argument needs to begin with a dash. If a dash is present in the first argument, &quot;HTTP::DAV&quot; assumes dashes for the subsequent ones.</p>
<p>Each method can also be called with unnamed parameters which often makes sense for methods with only one parameter. But the developer will need to ensure that the parameters are passed in the correct order (as listed in the docs).</p>

<pre> Doc:     method( -url=&gt;$url, [-depth=&gt;$depth] )
 Named:   $d-&gt;method( -url=&gt;$url, -depth=&gt;$d ); # VALID
 Named:   $d-&gt;method( -Depth=&gt;$d, -Url=&gt;$url ); # VALID
 Named:   $d-&gt;method( Depth=&gt;$d,  Url=&gt;$url );  # INVALID (needs -)
 Named:   $d-&gt;method( -Arg2=&gt;$val2 ); # INVALID, ARG1 is not optional
 Unnamed: $d-&gt;method( $val1 );        # VALID
 Unnamed: $d-&gt;method( $val2,$val1 );  # INVALID, ARG1 must come first.
</pre>
<p>IMPORTANT POINT!!!! If you specify a named parameter first but then forget for the second and third parameters, you WILL get weird things happen. E.g. this is bad:</p>

<pre> $d-&gt;method( -url=&gt;$url, $arg2, $arg3 ); # BAD BAD BAD
</pre> <h3>THINGS YOU NEED TO KNOW</h3>
<p>In all of the methods specified in &quot;PUBLIC METHODS&quot; there are some common concepts you'll need to understand:</p>
<ul> <li>URLs represent an absolute or relative URI.  <pre>  -url=&gt;&quot;host.org/dav_dir/&quot;  # Absolute
  -url=&gt;&quot;/dav_dir/&quot;          # Relative
  -url=&gt;&quot;file.txt&quot;           # Relative
    </pre> <p>You can only use a relative URL if you have already &quot;open&quot;ed an absolute URL.</p> <p>The HTTP::DAV module now consistently uses the named parameter: URL. The lower-level HTTP::DAV::Resource interface inconsistently interchanges URL and URI. I'm working to resolve this, in the meantime, you'll just need to remember to use the right one by checking the documentation if you need to mix up your use of both interfaces.</p> </li> <li>GLOBS <p>Some methods accept wildcards in the URL. A wildcard can be used to indicate that the command should perform the command on all Resources that match the wildcard. These wildcards are called GLOBS.</p> <p>The glob may contain the characters &quot;*&quot;, &quot;?&quot; and the set operator &quot;[...]&quot; where ... contains multiple characters ([1t2]) or a range such ([1-5]). For the curious, the glob is converted to a regex and then matched: &quot;*&quot; to &quot;.*&quot;, &quot;?&quot; to &quot;.&quot;, and the [] is left untouched.</p> <p>It is important to note that globs only operate at the leaf-level. For instance &quot;/my_dir/*/file.txt&quot; is not a valid glob.</p> <p>If a glob matches no URL's the command will fail (which normally means returns 0).</p> <p>Globs are useful in conjunction with CALLBACKS to provide feedback as each operation completes.</p> <p>See the documentation for each method to determine whether it supports globbing.</p> <p>Globs are useful for interactive style applications (see the source code for &quot;dave&quot; as an example).</p> <p>Example globs:</p>  <pre>   $dav1-&gt;delete(-url=&gt;&quot;/my_dir/file[1-3]&quot;);     # Matches file1, file2, file3
   $dav1-&gt;delete(-url=&gt;&quot;/my_dir/file[1-3]*.txt&quot;);# Matches file1*.txt,file2*.txt,file3*.txt
   $dav1-&gt;delete(-url=&gt;&quot;/my_dir/*/file.txt&quot;);    # Invalid. Can only match at leaf-level
    </pre> </li> <li>CALLBACKS <p>Callbacks are used by some methods (primarily get and put) to give the caller some insight as to how the operation is progressing. A callback allows you to define a subroutine as defined below and pass a reference (\&amp;ref) to the method.</p> <p>The rationale behind the callback is that a recursive get/put or an operation against many files (using a &quot;glob&quot;) can actually take a long time to complete.</p> <p>Example callback:</p>  <pre>   $d-&gt;get( -url=&gt;$url, -to=&gt;$to, -callback=&gt;\&amp;mycallback );
    </pre> <p>Your callback function MUST accept arguments as follows: <br/> sub cat_callback { <br/> my($status,$mesg,$url,$so_far,$length,$data) = @_; <br/> ... <br/> }</p> <p>The &quot;status&quot; argument specifies whether the operation has succeeded (1), failed (0), or is in progress (-1).</p> <p>The &quot;mesg&quot; argument is a status message. The status message could contain any string and often contains useful error messages or success messages.</p> <p>The &quot;url&quot; the remote URL.</p> <p>The &quot;so_far&quot;, &quot;length&quot; - these parameters indicate how many bytes have been downloaded and how many we should expect. This is useful for doing &quot;56% to go&quot; style-gauges.</p> <p>The &quot;data&quot; parameter - is the actual data transferred. The &quot;cat&quot; command uses this to print the data to the screen. This value will be empty for &quot;put&quot;.</p> <p>See the source code of &quot;dave&quot; for a useful sample of how to setup a callback.</p> <p>Note that these arguments are NOT named parameters.</p> <p>All error messages set during a &quot;multi-operation&quot; request (for instance a recursive get/put) are also retrievable via the errors() function once the operation has completed. See &quot;ERROR HANDLING&quot; for more information.</p> </li>
</ul> <h3>PUBLIC METHODS</h3>
<dl> 
<dt><b>new(USERAGENT)</b></dt> 
 
<dt><b>new(USERAGENT, HEADERS)</b></dt> 
<dd>Creates a new &quot;HTTP::DAV&quot; client  <pre> $d = HTTP::DAV-&gt;new();
    </pre> <p>The &quot;-useragent&quot; parameter allows you to pass your own <b>user agent object</b> and expects an &quot;HTTP::DAV::UserAgent&quot; object. See the &quot;dave&quot; program for an advanced example of a custom UserAgent that interactively prompts the user for their username and password.</p> <p>The &quot;-headers&quot; parameter allows you to specify a list of headers to be sent along with all requests. This can be either a hashref like:</p>  <pre>  { &quot;X-My-Header&quot; =&gt; &quot;value&quot;, ... }
    </pre> <p>or a HTTP::Headers object.</p> </dd> 
<dt><b>credentials(USER,PASS,[URL],[REALM])</b></dt> 
<dd>sets authorization credentials for a &quot;URL&quot; and/or &quot;REALM&quot;. <p>When the client hits a protected resource it will check these credentials to see if either the &quot;URL&quot; or &quot;REALM&quot; match the authorization response.</p> <p>Either &quot;URL&quot; or &quot;REALM&quot; must be provided.</p> <p>returns no value</p> <p>Example:</p>  <pre> $d-&gt;credentials( -url=&gt;'myhost.org:8080/test/',
                  -user=&gt;'pcollins',
                  -pass=&gt;'mypass');
    </pre> </dd> 
<dt><b>DebugLevel($val)</b></dt> 
<dd>sets the debug level to $val. 0=off 3=noisy. <p>$val default is 0.</p> <p>returns no value.</p> <p>When the value is greater than 1, the &quot;HTTP::DAV::Comms&quot; module will log all of the client&lt;=&gt;server interactions into /tmp/perldav_debug.txt.</p> </dd>
</dl> <h3>DAV OPERATIONS</h3>
<p>For all of the following operations, URL can be absolute (http://host.org/dav/) or relative (../dir2/). The only operation that requires an absolute URL is open.</p>
<dl> 
<dt><b>copy(URL,DEST,[OVERWRITE],[DEPTH])</b></dt> 
<dd>copies one remote resource to another</dd>
</dl> <dl> 
<dt>&quot;-url&quot;</dt> 
<dd>is the remote resource you'd like to copy. Mandatory</dd> 
<dt>&quot;-dest&quot;</dt> 
<dd>is the remote target for the copy command. Mandatory</dd> 
<dt>&quot;-overwrite&quot;</dt> 
<dd>optionally indicates whether the server should fail if the target exists. Valid values are &quot;T&quot; and &quot;F&quot; (1 and 0 are synonymous). Default is T.</dd> 
<dt>&quot;-depth&quot;</dt> 
<dd>optionally indicates whether the server should do a recursive copy or not. Valid values are 0 and (1 or &quot;infinity&quot;). Default is &quot;infinity&quot; (1).</dd>
</dl> <p>The return value is always 1 or 0 indicating success or failure.</p>
<p>Requires a working resource to be set before being called. See &quot;open&quot;.</p>
<p>Note: if either 'URL' or 'DEST' are locked by this dav client, then the lock headers will be taken care of automatically. If the either of the two URL's are locked by someone else, the server should reject the request.</p>
<p><b>copy examples:</b></p>

<pre>  $d-&gt;open(-url=&gt;&quot;host.org/dav_dir/&quot;);
</pre>
<p>Recursively copy dir1/ to dir2/</p>

<pre>  $d-&gt;copy(-url=&gt;&quot;dir1/&quot;, -dest=&gt;&quot;dir2/&quot;);
</pre>
<p>Non-recursively and non-forcefully copy dir1/ to dir2/</p>

<pre>  $d-&gt;copy(-url=&gt;&quot;dir1/&quot;, -dest=&gt;&quot;dir2/&quot;,-overwrite=&gt;0,-depth=&gt;0);
</pre>
<p>Create a copy of dir1/file.txt as dir2/file.txt</p>

<pre>  $d-&gt;cwd(-url=&gt;&quot;dir1/&quot;);
  $d-&gt;copy(&quot;file.txt&quot;,&quot;../dir2&quot;);
</pre>
<p>Create a copy of file.txt as dir2/new_file.txt</p>

<pre>  $d-&gt;copy(&quot;file.txt&quot;,&quot;/dav_dir/dir2/new_file.txt&quot;)
</pre> <dl> 
<dt><b>cwd(URL)</b></dt> 
<dd>changes the remote working directory. <p>This is synonymous to open except that the URL can be relative and may contain a &quot;glob&quot; (the first match in a glob will be used).</p>  <pre>  $d-&gt;open(&quot;host.org/dav_dir/dir1/&quot;);
  $d-&gt;cwd(&quot;../dir2&quot;);
  $d-&gt;cwd(-url=&gt;&quot;../dir1&quot;);
    </pre> <p>The return value is always 1 or 0 indicating success or failure.</p> <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>You can not cwd to files, only collections (directories).</p> </dd> 
<dt><b>delete(URL)</b></dt> 
<dd>deletes a remote resource.  <pre>  $d-&gt;open(&quot;host.org/dav_dir/&quot;);
  $d-&gt;delete(&quot;index.html&quot;);
  $d-&gt;delete(&quot;./dir1&quot;);
  $d-&gt;delete(-url=&gt;&quot;/dav_dir/dir2/file*&quot;,-callback=&gt;\&amp;mycallback);
    </pre> </dd> 
<dt>&quot;-url&quot;</dt> 
<dd>is the remote resource(s) you'd like to delete. It can be a file, directory or &quot;glob&quot;.</dd> 
<dt>&quot;-callback&quot; is a reference to a callback function which will be called everytime a file is deleted. This is mainly useful when used in conjunction with GLOBS deletes. See callbacks</dt> 
<dd>The return value is always 1 or 0 indicating success or failure. <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>This command will recursively delete directories. BE CAREFUL of uninitialised file variables in situation like this: $d-&gt;delete(&quot;$dir/$file&quot;). This will trash your $dir if $file is not set.</p> </dd> 
<dt><b>get(URL,[TO],[CALLBACK])</b></dt> 
<dd>downloads the file or directory at &quot;URL&quot; to the local location indicated by &quot;TO&quot;.</dd>
</dl> <dl> 
<dt>&quot;-url&quot;</dt> 
<dd>is the remote resource you'd like to get. It can be a file or directory or a &quot;glob&quot;.</dd> 
<dt>&quot;-to&quot;</dt> 
<dd>is where you'd like to put the remote resource. The -to parameter can be:  <pre> - a B&lt;filename&gt; indicating where to save the contents.
 - a B&lt;FileHandle reference&gt;.
 - a reference to a B&lt;scalar object&gt; into which the contents will be saved.
    </pre> <p>If the &quot;-url&quot; matches multiple files (via a glob or a directory download), then the &quot;get&quot; routine will return an error if you try to use a FileHandle reference or a scalar reference.</p> </dd> 
<dt>&quot;-callback&quot;</dt> 
<dd>is a reference to a callback function which will be called everytime a file is completed downloading. The idea of the callback function is that some recursive get's can take a very long time and the user may require some visual feedback. See CALLBACKS for an examples and how to use a callback.</dd>
</dl> <p>The return value of get is always 1 or 0 indicating whether the entire get sequence was a success or if there was ANY failures. For instance, in a recursive get, if the server couldn't open 1 of the 10 remote files, for whatever reason, then the return value will be 0. This is so that you can have your script call the errors() routine to handle error conditions.</p>
<p>Previous versions of HTTP::DAV allowed the return value to be the file contents if no -to attribute was supplied. This functionality is deprecated.</p>
<p>Requires a working resource to be set before being called. See &quot;open&quot;.</p>
<p><b>get examples:</b></p>

<pre>  $d-&gt;open(&quot;host.org/dav_dir/&quot;);
</pre>
<p>Recursively get remote my_dir/ to .</p>

<pre>  $d-&gt;get(&quot;my_dir/&quot;,&quot;.&quot;);
</pre>
<p>Recursively get remote my_dir/ to /tmp/my_dir/ calling &amp;mycallback($success,$mesg) everytime a file operation is completed.</p>

<pre>  $d-&gt;get(&quot;my_dir&quot;,&quot;/tmp&quot;,\&amp;mycallback);
</pre>
<p>Get remote my_dir/index.html to /tmp/index.html</p>

<pre>  $d-&gt;get(-url=&gt;&quot;/dav_dir/my_dir/index.html&quot;,-to=&gt;&quot;/tmp&quot;);
</pre>
<p>Get remote index.html to /tmp/index1.html</p>

<pre>  $d-&gt;get(&quot;index.html&quot;,&quot;/tmp/index1.html&quot;);
</pre>
<p>Get remote index.html to a filehandle</p>

<pre>  my $fh = new FileHandle;
  $fh-&gt;open(&quot;&gt;/tmp/index1.html&quot;);
  $d-&gt;get(&quot;index.html&quot;,\$fh);
</pre>
<p>Get remote index.html as a scalar (into the string $file_contents):</p>

<pre>  my $file_contents;
  $d-&gt;get(&quot;index.html&quot;,\$file_contents);
</pre>
<p>Get all of the files matching the globs file1* and file2*:</p>

<pre>  $d-&gt;get(&quot;file[12]*&quot;,&quot;/tmp&quot;);
</pre>
<p>Get all of the files matching the glob file?.html:</p>

<pre>  $d-&gt;get(&quot;file?.html&quot;,&quot;/tmp&quot;); # downloads file1.html and file2.html but not file3.html or file1.txt
</pre>
<p>Invalid glob:</p>

<pre>  $d-&gt;get(&quot;/dav_dir/*/index.html&quot;,&quot;/tmp&quot;); # Can not glob like this.
</pre> <dl> 
<dt><b>lock([URL],[OWNER],[DEPTH],[TIMEOUT],[SCOPE],[TYPE])</b></dt> 
<dd>locks a resource. If URL is not specified, it will lock the current working resource (opened resource).  <pre>   $d-&gt;lock( -url     =&gt; &quot;index.html&quot;,
             -owner   =&gt; &quot;Patrick Collins&quot;,
             -depth   =&gt; &quot;infinity&quot;,
             -scope   =&gt; &quot;exclusive&quot;,
             -type    =&gt; &quot;write&quot;,
             -timeout =&gt; &quot;10h&quot; )
    </pre> <p>See &quot;HTTP::DAV::Resource&quot; <b>lock()</b> for details of the above parameters.</p> <p>The return value is always 1 or 0 indicating success or failure.</p> <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>When you lock a resource, the lock is held against the current HTTP::DAV object. In fact, the locks are held in a &quot;HTTP::DAV::ResourceList&quot; object. You can operate against all of the locks that you have created as follows:</p>  <pre>  ## Print and unlock all locks that we own.
  my $rl_obj = $d-&gt;get_lockedresourcelist();
  foreach $resource ( $rl_obj-&gt;get_resources() ) {
      @locks = $resource-&gt;get_locks(-owned=&gt;1);
      foreach $lock ( @locks ) { 
        print $resource-&gt;get_uri . &quot;\n&quot;;
        print $lock-&gt;as_string . &quot;\n&quot;;
      }
      ## Unlock them?
      $resource-&gt;unlock;
  }
    </pre> <p>Typically, a simple $d-&gt;unlock($uri) will suffice.</p> <p><b>lock example</b></p>  <pre>  $d-&gt;lock($uri, -timeout=&gt;&quot;1d&quot;);
  ...
  $d-&gt;put(&quot;/tmp/index.html&quot;,$uri);
  $d-&gt;unlock($uri);
    </pre> </dd> 
<dt><b>mkcol(URL)</b></dt> 
<dd>make a remote collection (directory) <p>The return value is always 1 or 0 indicating success or failure.</p> <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p>  <pre>  $d-&gt;open(&quot;host.org/dav_dir/&quot;);
  $d-&gt;mkcol(&quot;new_dir&quot;);                  # Should succeed
  $d-&gt;mkcol(&quot;/dav_dir/new_dir&quot;);         # Should succeed
  $d-&gt;mkcol(&quot;/dav_dir/new_dir/xxx/yyy&quot;); # Should fail
    </pre> </dd> 
<dt><b>move(URL,DEST,[OVERWRITE],[DEPTH])</b></dt> 
<dd>moves one remote resource to another</dd>
</dl> <dl> 
<dt>&quot;-url&quot;</dt> 
<dd>is the remote resource you'd like to move. Mandatory</dd> 
<dt>&quot;-dest&quot;</dt> 
<dd>is the remote target for the move command. Mandatory</dd> 
<dt>&quot;-overwrite&quot;</dt> 
<dd>optionally indicates whether the server should fail if the target exists. Valid values are &quot;T&quot; and &quot;F&quot; (1 and 0 are synonymous). Default is T.</dd>
</dl> <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p>
<p>The return value is always 1 or 0 indicating success or failure.</p>
<p>Note: if either 'URL' or 'DEST' are locked by this dav client, then the lock headers will be taken care of automatically. If either of the two URL's are locked by someone else, the server should reject the request.</p>
<p><b>move examples:</b></p>

<pre>  $d-&gt;open(-url=&gt;&quot;host.org/dav_dir/&quot;);
</pre>
<p>move dir1/ to dir2/</p>

<pre>  $d-&gt;move(-url=&gt;&quot;dir1/&quot;, -dest=&gt;&quot;dir2/&quot;);
</pre>
<p>non-forcefully move dir1/ to dir2/</p>

<pre>  $d-&gt;move(-url=&gt;&quot;dir1/&quot;, -dest=&gt;&quot;dir2/&quot;,-overwrite=&gt;0);
</pre>
<p>Move dir1/file.txt to dir2/file.txt</p>

<pre>  $d-&gt;cwd(-url=&gt;&quot;dir1/&quot;);
  $d-&gt;move(&quot;file.txt&quot;,&quot;../dir2&quot;);
</pre>
<p>move file.txt to dir2/new_file.txt</p>

<pre>  $d-&gt;move(&quot;file.txt&quot;,&quot;/dav_dir/dir2/new_file.txt&quot;)
</pre> <dl> 
<dt><b>open(URL)</b></dt> 
<dd>opens the directory (collection resource) at URL. <p>open will perform a propfind against URL. If the server does not understand the request then the open will fail.</p> <p>Similarly, if the server indicates that the resource at URL is NOT a collection, the open command will fail.</p> </dd> 
<dt><b>options([URL])</b></dt> 
<dd>Performs an OPTIONS request against the URL or the working resource if URL is not supplied. <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>The return value is a string of comma separated OPTIONS that the server states are legal for URL or undef otherwise.</p> <p>A fully compliant DAV server may offer as many methods as: OPTIONS, TRACE, GET, HEAD, DELETE, PUT, COPY, MOVE, PROPFIND, PROPPATCH, LOCK, UNLOCK</p> <p>Note: IIS5 does not support PROPPATCH or LOCK on collections.</p> <p>Example:</p>  <pre> $options = $d-&gt;options($url);
 print $options . &quot;\n&quot;;
 if ($options=~ /\bPROPPATCH\b/) {
    print &quot;OK to proppatch\n&quot;;
 }
    </pre> <p>Or, put more simply:</p>  <pre> if ( $d-&gt;options($url) =~ /\bPROPPATCH\b/ ) {
    print &quot;OK to proppatch\n&quot;;
 }
    </pre> </dd> 
<dt><b>propfind([URL],[DEPTH])</b></dt> 
<dd>Perform a propfind against URL at DEPTH depth. <p>&quot;-depth&quot; can be used to specify how deep the propfind goes. &quot;0&quot; is collection only. &quot;1&quot; is collection and it's immediate members (This is the default value). &quot;infinity&quot; is the entire directory tree. Note that most DAV compliant servers deny &quot;infinity&quot; depth propfinds for security reasons.</p> <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>The return value is an &quot;HTTP::DAV::Resource&quot; object on success or 0 on failure.</p> <p>The Resource object can be used for interrogating properties or performing other operations.</p>  <pre> ## Print collection or content length
 if ( $r=$d-&gt;propfind( -url=&gt;&quot;/my_dir&quot;, -depth=&gt;1) ) {
    if ( $r-&gt;is_collection ) {
       print &quot;Collection\n&quot; 
       print $r-&gt;get_resourcelist-&gt;as_string . &quot;\n&quot;
    } else {
       print $r-&gt;get_property(&quot;getcontentlength&quot;) .&quot;\n&quot;;
    }
 }
    </pre> <p>Please note that although you may set a different namespace for a property of a resource during a set_prop, HTTP::DAV currently ignores all XML namespaces so you will get clashes if two properties have the same name but in different namespaces. Currently this is unavoidable but I'm working on the solution.</p> </dd> 
<dt><b>proppatch([URL],[NAMESPACE],PROPNAME,PROPVALUE,ACTION,[NSABBR])</b></dt> 
<dd>If &quot;-action&quot; equals &quot;set&quot; then we set a property named &quot;-propname&quot; to &quot;-propvalue&quot; in the namespace &quot;-namespace&quot; for &quot;-url&quot;. <p>If &quot;-action&quot; equals &quot;remove&quot; then we unset a property named &quot;-propname&quot; in the namespace &quot;-namespace&quot; for &quot;-url&quot;.</p> <p>If no action is supplied then the default action is &quot;set&quot;.</p> <p>The return value is an &quot;HTTP::DAV::Resource&quot; object on success or 0 on failure.</p> <p>The Resource object can be used for interrogating properties or performing other operations.</p> <p>To explicitly set a namespace in which to set the propname then you can use the &quot;-namespace&quot; and &quot;-nsabbr&quot; (namespace abbreviation) parameters. But you're welcome to play around with DAV namespaces.</p> <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>It is recommended that you use &quot;set_prop&quot; and &quot;unset_prop&quot; instead of proppatch for readability.</p> <p>&quot;set_prop&quot; simply calls &quot;proppatch(-action=&quot;set)&gt; and &quot;unset_prop&quot; calls &quot;proppatch(-action=&quot;&quot;remove&quot;)&gt;</p> <p>See &quot;set_prop&quot; and &quot;unset_prop&quot; for examples.</p> </dd> 
<dt><b>put(LOCAL,[URL],[CALLBACK],[HEADERS])</b></dt> 
<dd>uploads the files or directories at &quot;-local&quot; to the remote destination at &quot;-url&quot;. <p>&quot;-local&quot; points to a file, directory or series of files or directories (indicated by a glob).</p> <p>If the filename contains any of the characters `*', `?' or `[' it is a candidate for filename substitution, also known as ``globbing''. This word is then regarded as a pattern (``glob-pattern''), and replaced with an alphabetically sorted list of file names which match the pattern.</p> <p>One can upload/put a string by passing a reference to a scalar in the -local parameter. See example below.</p> <p>put requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>The return value is always 1 or 0 indicating success or failure.</p> <p>See <b>get()</b> for a description of what the optional callback parameter does.</p> <p>You can also pass a &quot;-headers&quot; argument. That allows one to specify custom HTTP headers. It can be either a hashref with header names and values, or a HTTP::Headers object.</p> <p><b>put examples:</b></p> <p>Put a string to the server:</p>  <pre>  my $myfile = &quot;This is the contents of a file to be uploaded\n&quot;;
  $d-&gt;put(-local=&gt;\$myfile,-url=&gt;&quot;http://www.host.org/dav_dir/file.txt&quot;);
    </pre> <p>Put a local file to the server:</p>  <pre>  $d-&gt;put(-local=&gt;&quot;/tmp/index.html&quot;,-url=&gt;&quot;http://www.host.org/dav_dir/&quot;);
    </pre> <p>Put a series of local files to the server:</p>  <pre>  In these examples, /tmp contains file1.html, file1, file2.html, 
  file2.txt, file3.html, file2/
  $d-&gt;put(-local=&gt;&quot;/tmp/file[12]*&quot;,-url=&gt;&quot;http://www.host.org/dav_dir/&quot;);
  
  uploads file1.html, file1, file2.html, file2.txt and the directory file2/ to dav_dir/.
    </pre> </dd> 
<dt><b>set_prop([URL],[NAMESPACE],PROPNAME,PROPVALUE)</b></dt> 
<dd>Sets a property named &quot;-propname&quot; to &quot;-propvalue&quot; in the namespace &quot;-namespace&quot; for &quot;-url&quot;. <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>The return value is an &quot;HTTP::DAV::Resource&quot; object on success or 0 on failure.</p> <p>The Resource object can be used for interrogating properties or performing other operations.</p> <p>Example:</p>  <pre> if ( $r = $d-&gt;set_prop(-url=&gt;$url,
              -namespace=&gt;&quot;dave&quot;,
              -propname=&gt;&quot;author&quot;,
              -propvalue=&gt;&quot;Patrick Collins&quot;
             ) ) {
    print &quot;Author property set\n&quot;;
 } else {
    print &quot;set_prop failed:&quot; . $d-&gt;message . &quot;\n&quot;;
 }
    </pre> <p>See the note in propfind about namespace support in HTTP::DAV. They're settable, but not readable.</p> </dd> 
<dt><b>steal([URL])</b></dt> 
<dd>forcefully steals any locks held against URL. <p>steal will perform a propfind against URL and then, any locks that are found will be unlocked one by one regardless of whether we own them or not.</p> <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>The return value is always 1 or 0 indicating success or failure. If multiple locks are found and unlocking one of them fails then the operation will be aborted.</p>  <pre> if ($d-&gt;steal()) {
    print &quot;Steal succeeded\n&quot;;
 } else {
    print &quot;Steal failed: &quot;. $d-&gt;message() . &quot;\n&quot;;
 }
    </pre> </dd> 
<dt><b>unlock([URL])</b></dt> 
<dd>unlocks any of our locks on URL. <p>Requires a working resource to be set before being called. See &quot;open&quot;.</p> <p>The return value is always 1 or 0 indicating success or failure.</p>  <pre> if ($d-&gt;unlock()) {
    print &quot;Unlock succeeded\n&quot;;
 } else {
    print &quot;Unlock failed: &quot;. $d-&gt;message() . &quot;\n&quot;;
 }
    </pre> </dd> 
<dt><b>unset_prop([URL],[NAMESPACE],PROPNAME)</b></dt> 
<dd>Unsets a property named &quot;-propname&quot; in the namespace &quot;-namespace&quot; for &quot;-url&quot;. Requires a working resource to be set before being called. See &quot;open&quot;. <p>The return value is an &quot;HTTP::DAV::Resource&quot; object on success or 0 on failure.</p> <p>The Resource object can be used for interrogating properties or performing other operations.</p> <p>Example:</p>  <pre> if ( $r = $d-&gt;unset_prop(-url=&gt;$url,
              -namespace=&gt;&quot;dave&quot;,
              -propname=&gt;&quot;author&quot;,
             ) ) {
    print &quot;Author property was unset\n&quot;;
 } else {
    print &quot;set_prop failed:&quot; . $d-&gt;message . &quot;\n&quot;;
 }
    </pre> <p>See the note in propfind about namespace support in HTTP::DAV. They're settable, but not readable.</p> </dd>
</dl> <h3>ACCESSOR METHODS</h3>
<dl> 
<dt><b>get_user_agent</b></dt> 
<dd>Returns the clients' working &quot;HTTP::DAV::UserAgent&quot; object. <p>You may want to interact with the &quot;HTTP::DAV::UserAgent&quot; object to modify request headers or provide advanced authentication procedures. See dave for an advanced authentication procedure.</p> </dd> 
<dt><b>get_last_request</b></dt> 
<dd>Takes no arguments and returns the clients' last outgoing &quot;HTTP::Request&quot; object. <p>You would only use this to inspect a request that has already occurred.</p> <p>If you would like to modify the &quot;HTTP::Request&quot; BEFORE the HTTP request takes place (for instance to add another header), you will need to get the &quot;HTTP::DAV::UserAgent&quot; using &quot;get_user_agent&quot; and interact with that.</p> </dd> 
<dt><b>get_workingresource</b></dt> 
<dd>Returns the currently &quot;opened&quot; or &quot;working&quot; resource (&quot;HTTP::DAV::Resource&quot;). <p>The working resource is changed whenever you open a url or use the cwd command.</p> <p>e.g. <br/> $r = $d-&gt;get_workingresource <br/> print &quot;pwd: &quot; . $r-&gt;get_uri . &quot;\n&quot;;</p> </dd> 
<dt><b>get_workingurl</b></dt> 
<dd>Returns the currently &quot;opened&quot; or &quot;working&quot; &quot;URL&quot;. <p>The working resource is changed whenever you open a url or use the cwd command.</p>  <pre>  print &quot;pwd: &quot; . $d-&gt;get_workingurl . &quot;\n&quot;;
    </pre> </dd> 
<dt><b>get_lockedresourcelist</b></dt> 
<dd>Returns an &quot;HTTP::DAV::ResourceList&quot; object that represents all of the locks we've created using THIS dav client.  <pre>  print &quot;pwd: &quot; . $d-&gt;get_workingurl . &quot;\n&quot;;
    </pre> </dd> 
<dt><b>get_absolute_uri(REL_URI,[BASE_URI])</b></dt> 
<dd>This is a useful utility function which joins &quot;BASE_URI&quot; and &quot;REL_URI&quot; and returns a new URI. <p>If &quot;BASE_URI&quot; is not supplied then the current working resource (as indicated by get_workingurl) is used. If &quot;BASE_URI&quot; is not set and there is no current working resource the &quot;REL_URI&quot; will be returned.</p> <p>For instance: <br/> $d-&gt;open(&quot;http://host.org/webdav/dir1/&quot;);</p>  <pre> # Returns &quot;http://host.org/webdav/dir2/&quot;
 $d-&gt;get_absolute_uri(-rel_uri=&gt;&quot;../dir2&quot;);
 # Returns &quot;http://x.org/dav/dir2/file.txt&quot;
 $d-&gt;get_absolute_uri(-rel_uri  =&gt;&quot;dir2/file.txt&quot;,
                      -&gt;base_uri=&gt;&quot;http://x.org/dav/&quot;);
    </pre> <p>Note that it subtly takes care of trailing slashes.</p> </dd>
</dl> <h3>ERROR HANDLING METHODS</h3>
<dl> 
<dt><b>message</b></dt> 
<dd>&quot;message&quot; gets the last success or error message. <p>The return value is always a scalar (string) and will change everytime a dav operation is invoked (lock, cwd, put, etc).</p> <p>See also &quot;errors&quot; for operations which contain multiple error messages.</p> </dd> 
<dt><b>errors</b></dt> 
<dd>Returns an @array of error messages that had been set during a multi-request operation. <p>Some of &quot;HTTP::DAV&quot;'s operations perform multiple request to the server. At the time of writing only put and get are considered multi-request since they can operate recursively requiring many HTTP requests.</p> <p>In these situations you should check the errors array if to determine if any of the requests failed.</p> <p>The &quot;errors&quot; function is used for multi-request operations and not to be confused with a multi-status server response. A multi-status server response is when the server responds with multiple error messages for a SINGLE request. To deal with multi-status responses, see &quot;HTTP::DAV::Response&quot;.</p>  <pre> # Recursive put
 if (!$d-&gt;put( &quot;/tmp/my_dir&quot;, $url ) ) {
    # Get the overall message
    print $d-&gt;message;
    # Get the individual messages
    foreach $err ( $d-&gt;errors ) { print &quot;  Error:$err\n&quot; }
 }
    </pre> </dd> 
<dt><b>is_success</b></dt> 
<dd>Returns the status of the last DAV operation performed through the HTTP::DAV interface. <p>This value will always be the same as the value returned from an HTTP::DAV::method. For instance:</p>  <pre>  # This will always evaluate to true
  ($d-&gt;lock($url) eq $d-&gt;is_success) ?
    </pre> <p>You may want to use the is_success method if you didn't capture the return value immediately. But in most circumstances you're better off just evaluating as follows: <br/> if($d-&gt;lock($url)) { ... }</p> </dd> 
<dt><b>get_last_response</b></dt> 
<dd>Takes no arguments and returns the last seen &quot;HTTP::DAV::Response&quot; object. <p>You may want to use this if you have just called a propfind and need the individual error messages returned in a MultiStatus.</p> <p>If you find that you're using <b>get_last_response()</b> method a lot, you may be better off using the more advanced &quot;HTTP::DAV&quot; interface and interacting with the HTTP::DAV::* interfaces directly as discussed in the intro. For instance, if you find that you're always wanting a detailed understanding of the server's response headers or messages, then you're probably better off using the &quot;HTTP::DAV::Resource&quot; methods and interpreting the &quot;HTTP::DAV::Response&quot; directly.</p> <p>To perform detailed analysis of the server's response (if for instance you got back a multistatus response) you can call get_last_response() which will return to you the most recent response object (always the result of the last operation, PUT, PROPFIND, etc). With the returned HTTP::DAV::Response object you can handle multi-status responses.</p> <p>For example:</p>  <pre>   # Print all of the messages in a multistatus response
   if (! $d-&gt;unlock($url) ) {
      $response = $d-&gt;get_last_response();
      if ($response-&gt;is_multistatus() ) {
        foreach $num ( 0 .. $response-&gt;response_count() ) {
           ($err_code,$mesg,$url,$desc) =
              $response-&gt;response_bynum($num);
           print &quot;$mesg ($err_code) for $url\n&quot;;
        }
      }
   }
    </pre> </dd>
</dl> <h3>ADVANCED METHODS</h3>
<dl> 
<dt><b>new_resource</b></dt> 
<dd>Creates a new resource object with which to play. This is the preferred way of creating an &quot;HTTP::DAV::Resource&quot; object if required. Why? Because each Resource object needs to sit within a global HTTP::DAV client. Also, because the new_resource routine checks the &quot;HTTP::DAV&quot; locked resource list before creating a new object.  <pre>    $dav-&gt;new_resource( -uri =&gt; &quot;http://...&quot; );
    </pre> </dd> 
<dt><b>set_workingresource(URL)</b></dt> 
<dd>Sets the current working resource to URL. <p>You shouldn't need this method. Call open or cwd to set the working resource.</p> <p>You CAN call set_workingresource() but you will need to perform a &quot;propfind&quot; immediately following it to ensure that the working resource is valid.</p> </dd>
</dl> <h2>INSTALLATION, TODO, MAILING LISTS and REVISION HISTORY</h2>
<p>[OUTDATED]</p>
<p>Please see the primary HTTP::DAV webpage at (http://www.webdav.org/perldav/http-dav/) or the README file in this library.</p> <h2>SEE ALSO</h2>
<p>You'll want to also read:</p>
<dl> 
<dt>&quot;HTTP::DAV::Response&quot;</dt> 
 
<dt>&quot;HTTP::DAV::Resource&quot;</dt> 
 
<dt>&quot;dave&quot;</dt> 

</dl>
<p>and maybe if you're more inquisitive:</p>
<dl> 
<dt>&quot;LWP::UserAgent&quot;</dt> 
 
<dt>&quot;HTTP::Request&quot;</dt> 
 
<dt>&quot;HTTP::DAV::Comms&quot;</dt> 
 
<dt>&quot;HTTP::DAV::Lock&quot;</dt> 
 
<dt>&quot;HTTP::DAV::ResourceList&quot;</dt> 
 
<dt>&quot;HTTP::DAV::Utils&quot;</dt> 

</dl> <h2>AUTHOR AND COPYRIGHT</h2>
<p>This module is Copyright (C) 2001-2008 by</p>

<pre>    Patrick Collins
    G03 Gloucester Place, Kensington
    Sydney, Australia
    Email: pcollins@cpan.org
    Phone: +61 2 9663 4916
</pre>
<p>All rights reserved.</p>
<p>Current co-maintainer of the module is Cosimo Streppone for Opera Software ASA, opera@cpan.org.</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>

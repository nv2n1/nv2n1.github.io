---

title: "dave(1)"
name: "dave"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dave/"
description: "dave – DAV Explorer"
---

<p>dave – DAV Explorer</p> <h2>SYNOPSIS</h2>
<pre><code>    dave [OPTIONS] URL</code></pre><p>e.g.</p><pre><code>   $ dave -u pcollins -p mypass www.host.org/dav_dir/
   ...
   dave&gt; get file.txt</code></pre><p>Use "dave -h" to get help on options.</p><p>Use "perldoc dave" for the whole manpage.</p><h2>DESCRIPTION</h2>
<p>dave is a powerful command-line program for interacting with WebDAV-enabled webservers. With dave you can:</p>
<ul> <li>get and put files</li> <li>make directories on a remote webserver</li> <li>remove files and directories from a remote webserver</li> <li>edit a file on the webserver with a single command</li> <li>recursively get a remote directory</li> <li>recursively put a local directory</li> <li>lock and unlock remote files and directories</li> <li>securely transfer over https</li> <li>authenticate using the safer Digest authentication</li>
</ul>
<p>Dave is a part of the PerlDAV project (http://www.webdav.org/perldav/) and is built on top of the HTTP::DAV perl API.</p>
<p>If you would like to script webdav interactions in Perl checkout the HTTP::DAV API as it's commands are the basis for dave's.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;-debug N&quot;</dt> 
<dd>Sets the debug level to N. 0=none. 3=noisy.</dd> 
<dt>&quot;-h&quot;</dt> 
<dd>Prints basic help and options.</dd> 
<dt>&quot;-man&quot;</dt> 
<dd>Prints the full manual (equivalent to perldoc dave). <p>You will need to use a pager like &quot;more&quot; or &quot;less&quot;. e.g.</p>  <pre>    dave -man |less
    </pre> </dd> 
<dt>&quot;-p &lt;password&gt;&quot;</dt> 
<dd>Sets the password to be used for the URL. You must also supply a user. See &quot;-u&quot;.</dd> 
<dt>&quot;-u &lt;username&gt;&quot;</dt> 
<dd>Sets the username to be used for the URL. You must also supply a pass. See &quot;-p&quot;.</dd> 
<dt>&quot;-tmpdir /some/path&quot;</dt> 
<dd>Create temporary files in &quot;/some/path&quot; instead of the default &quot;/tmp&quot;.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>cd URL</b></dt> 
<dd>changes directories  <pre>   dave&gt; open host.org/dav_dir/
   dave&gt; cd dir1
   dave&gt; cd ../dir2
    </pre> </dd> 
<dt><b>cat URL</b></dt> 
<dd>shows the contents of a remote file  <pre>   dave&gt; open host.org/dav_dir/
   dave&gt; cat index.html
    </pre> <p>Note: you cannot cat a directory (collection).</p> </dd> 
<dt><b>cp</b></dt> 
 
<dt><b>copy SOURCE_URL DEST_URL</b></dt> 
<dd>copies one remote resource to another  <pre>  dave&gt; open host.org/dav_dir/
    </pre> <p>Create a copy of dir1/ as dav2/</p>  <pre>  dave&gt; cp dir1 dav2
    </pre> <p>Create a copy of dir1/file.txt as dav2/file.txt</p>  <pre>  dave&gt; cd dir1
  dave&gt; copy file.txt ../dav2
    </pre> <p>Create a copy of file.txt as ../dav2/new_file.txt</p>  <pre>  dave&gt; copy file.txt dav2/new_file.txt
    </pre> <p>Aliases: cp</p> </dd> 
<dt><b>rmdir URL</b></dt> 
 
<dt><b>rm URL</b></dt> 
 
<dt><b>delete URL</b></dt> 
<dd>deletes a remote resource  <pre>   dave&gt; open host.org/dav_dir/
   dave&gt; delete index.html
   dave&gt; rmdir ./dir1
   dave&gt; delete /dav_dir/dir2/
   dave&gt; delete /dav_dir/*.html
    </pre> <p>This command recursively deletes directories. BE CAREFUL :)</p> <p>This command supported wildcards (globbing). See get.</p> <p>Aliases: rm, rmdir</p> </dd> 
<dt><b>edit URL</b></dt> 
<dd>edits the contents of a remote file  <pre>   dave&gt; open host.org/dav_dir/
   dave&gt; edit index.html
    </pre> <p>Edit is equivalent to the following sequence of commands:</p>  <pre>   LOCK index.html (if allowed)
   GET index.html /tmp/dave.perldav.421341234124
   sh $EDITOR /tmp/dave.perldav.421341234124
   PUT index.html (if modified)
   UNLOCK index.html (if locked)
    </pre> <p>Where $EDITOR is determined from the environment variables DAV_EDITOR or EDITOR.</p> <p>If DAV_EDITOR is set, it will use that, otherwise it will use EDITOR. If neither variables are set, then &quot;vi&quot; will be used.</p> <p>Notes:</p> <p>The lock only lasts for 10 hours.</p> <p>You cannot edit a directory (collection).</p> <p>The temporary save directory is editable by editing dave and changing TMP_DIR</p> </dd> 
<dt><b>get URL [FILE]</b></dt> 
<dd>downloads the file or directory at URL <p>If FILE is not specified it will be saved to your current working directory using the same name as the remote name.</p>  <pre>  dave&gt; open host.org/dav_dir/
    </pre> <p>Recursively get remote my_dir/ to .</p>  <pre>  dave&gt; get my_dir/
    </pre> <p>Recursively get remote my_dir/ to /tmp/my_dir/</p>  <pre>  dave&gt; get my_dir /tmp
    </pre> <p>Get remote my_dir/index.html to /tmp/index.html</p>  <pre>  dave&gt; get /dav_dir/my_dir/index.html /tmp
    </pre> <p>Get remote index.html to /tmp/index1.html</p>  <pre>  dave&gt; get index.html /tmp/index1.html
    </pre> <p>Use globs and save to /tmp</p>  <pre>  dave&gt; get index* /tmp                   # Gets index*.html, index*.txt, etc.
  dave&gt; get index*.html /tmp/index1.html  # Gets index*.html
  dave&gt; get index[12].htm?                # Gets file1 and file2, .htm and .html
    </pre> </dd> 
<dt><b>? [CMD]</b></dt> 
 
<dt><b>h [CMD]</b></dt> 
 
<dt><b>help [CMD]</b></dt> 
<dd>prints list of commands or help for CMD  <pre>  dave&gt; ?
  dave&gt; help get
    </pre> <p>Aliases: ?, h</p> </dd> 
<dt><b>lcd [DIR]</b></dt> 
<dd>changes local directory  <pre>  dave&gt; lcd /tmp
    </pre> </dd> 
<dt><b>lls [DIR]</b></dt> 
<dd>lists local directory contents  <pre>  dave&gt; lcd /tmp
  dave&gt; lls
  dave&gt; lls /home
    </pre> <p>This command simply execs the local ls command and is equivalent to &quot;!ls&quot;</p> </dd> 
<dt><b>lpwd</b></dt> 
<dd>prints the current working directory, locally <p>This command simply execs the local ls command and is equivalent to &quot;!pwd&quot;</p> </dd> 
<dt><b>dir [URL]</b></dt> 
 
<dt><b>ls [URL]</b></dt> 
<dd>lists remote directory contents or file props  <pre>  dave&gt; ls
  Listing of http://host.org/dav_dir/
                  ./          Aug 29 02:26  &lt;dir&gt;
     mtx_0.04.tar.gz   52640  Aug 11 11:45
          index.html    4580  Aug 11 11:45
      index0.04.html    4936  Nov 11  2000
              mydir/          Aug 19 21:14  &lt;dir&gt;,&lt;locked&gt;
  dave&gt; ls index.html
  URL: http://www.webdav.org/perldav/index.html
  Content-type: text/html
  Creation date: Sun Aug 12 21:58:02 2001
  Last modified:
  Size: 4580 bytes
  Locks supported: write/exclusive write/shared
  Locks:
    </pre> <p>Use propfind to get a similar printout of a collection (directory).</p> <p>Aliases: dir</p> </dd> 
<dt><b>lock [URL [TIMEOUT] [DEPTH]]</b></dt> 
<dd>locks a resource <p>Without a URL you will lock the current remote collection.</p> <p>TIMEOUT can be any of the following formats: <br/> 30s 30 seconds from now <br/> 10m ten minutes from now <br/> 1h one hour from now <br/> 1d tomorrow <br/> 3M in three months <br/> 10y in ten years time <br/> 2000-02-31 00:40:33 <br/> 2000-02-31</p> <p>Default is an infinite timeout</p> <p>See perldoc &quot;HTTP::DAV::Resource&quot; for more information about timeouts.</p> <p>DEPTH can be either &quot;0&quot; or &quot;infinity&quot; (default)</p> <p>Seeting the lock Scope and Type is not currently implemented. Let me know if you need it as it shouldn't be too much effort.</p> </dd> 
<dt><b>mkdir URL</b></dt> 
 
<dt><b>mkcol URL</b></dt> 
<dd>make a remote collection (directory)  <pre>  dave&gt; open host.org/dav_dir/
  dave&gt; mkcol new_dir
  dave&gt; mkdir /dav_dir/new_dir
    </pre> <p>Aliases: mkdir</p> </dd> 
<dt><b>mv</b></dt> 
 
<dt><b>move SOURCE_URL DEST_URL</b></dt> 
<dd>moves a remote resource to another  <pre>  dave&gt; open host.org/dav_dir/
    </pre> <p>Move dir1/ to dav2/</p>  <pre>  dave&gt; move dir1 dav2
    </pre> <p>Move file dir2/file.txt to ../file.txt</p>  <pre>  dave&gt; cd dir2
  dave&gt; move file.txt ..
    </pre> <p>Move file.txt to dav2/new_file.txt</p>  <pre>  dave&gt; move file.txt dav2/new_file.txt
    </pre> <p>Aliases: mv</p> </dd> 
<dt><b>open URL</b></dt> 
<dd>connects to the WebDAV-enabled server at URL  <pre>   dave&gt; open host.org/dav_dir/
    </pre> <p>Note that if authorization details are required you will be prompted for them.</p> <p>https and Digest authorization are not currently supported. Please let me know if you need it.</p> </dd> 
<dt><b>options [URL]</b></dt> 
<dd>show the HTTP methods allowed for a URL  <pre>   dave&gt; options index.html
   OPTIONS, GET, HEAD, POST, DELETE, TRACE, PROPFIND, 
   PROPPATCH, COPY, MOVE, LOCK, UNLOCK
    </pre> <p>Note that Microsoft's IIS does not support LOCK on collections (directories). Nor does it support PROPPATCH.</p> </dd> 
<dt><b>propfind [URL]</b></dt> 
<dd>show the properties of a resource  <pre>  dave&gt; propfind test
  URL: http://host.org/dav_dir/test/
  Content-type: httpd/unix-directory
  Creation date: Wed Aug 29 00:36:42 2001
  Last modified:
  Size:  bytes
  Locks supported: write/exclusive write/shared
  Locks:
    </pre> <p>Using ls will get you the same printout if you ls a file. But ls'ing a collection will show you the collections contents.</p> </dd> 
<dt><b>put FILE [URL]</b></dt> 
<dd>uploads a local file or directory to URL or the currently opened location. <p>If URL is an existing collection then the dir/file will be copied INTO that collection.</p>  <pre>  dave&gt; open host.org/dav_dir/
    </pre> <p>Recursively put local my_dir/ to host.org/dav_dir/my_dir/:</p>  <pre>  dave&gt; put my_dir/
    </pre> <p>Put local index.html to host.org/dav_dir/index1.html:</p>  <pre>  dave&gt; put /tmp/index.html index1.html
    </pre> <p>Put * to remote directory</p>  <pre>  dave&gt; put *
    </pre> <p>Put index[12].htm? to remote directory /dav_dir (/dav_dir must exist)</p>  <pre>  dave&gt; put index[12].htm? /dav_dir
    </pre> <p>Put index[1234].htm? to remote directory /dav_dir (/dav_dir must exist)</p>  <pre>  dave&gt; put index[1-4].htm? /dav_dir
    </pre> <p>Glob types supported are, * (matches any characters), ? (matches any one character), [...] (matches any characters in the set ...).</p> </dd> 
<dt><b>pwd</b></dt> 
<dd>prints the currently opened URL (working directory)  <pre> dave&gt; open host.org/dav_dir/
 dave&gt; cd new_dir/
 dave&gt; pwd
 http://host.org/dav_dir/new_dir/
    </pre> </dd> 
<dt><b>q</b></dt> 
 
<dt><b>bye</b></dt> 
 
<dt><b>quit</b></dt> 
<dd>exits dave <p>Note that dave does not unlock any locks created during your session.</p> <p>Aliases: q, quit</p> </dd> 
<dt><b>set URL PROPERTY VALUE [NAMESPACE]</b></dt> 
<dd>sets a custom property on a resource  <pre>   dave&gt; set file.txt author &quot;Patrick Collins&quot;
   dave&gt; set file.txt author &quot;Patrick Collins&quot; &quot;mynamespace&quot;
    </pre> <p>The NAMESPACE by default is &quot;DAV:&quot;.</p> </dd> 
<dt><b>!</b></dt> 
 
<dt><b>sh</b></dt> 
<dd>executes a local command (alias !)  <pre>   dave&gt; sh cat localfile
   dave&gt; !gzip localfile.gz
   dave&gt; ! &quot;cat localfile | less&quot;
    </pre> <p>Aliases: !</p> </dd> 
<dt><b>showlocks</b></dt> 
<dd>show my locks on a resource <p>Shows any locked resources that you've locked in this session.</p> <p>See &quot;propfind&quot; if you'd like to see anyone's locks held against a particular resource.</p> </dd> 
<dt><b>steal [URL]</b></dt> 
<dd>remove ANY locks on a resource <p>Useful if you accidentally forgot to unlock a resource from a previous session or if you think that somebody has forgotten to unlock a resource.</p> </dd> 
<dt><b>unlock [URL]</b></dt> 
<dd>unlocks a resource <p>Note that unlock will only unlock locks that you have created. Use steal if you want to forcefully unlock somebody else's lock.</p> </dd> 
<dt><b>unset URL PROPERTY [NAMESPACE]</b></dt> 
<dd>unsets a property from a resource  <pre>   dave&gt; unset file.txt author
   dave&gt; unset file.txt author &quot;mynamespace&quot;
    </pre> <p>The NAMESPACE by default is &quot;DAV:&quot;.</p> </dd>
</dl> <h2>GETTING HELP</h2>
<p>The perldav mailing list There is a mailing list for PerlDAV and dave for use by Developers and Users. Please see http://mailman.webdav.org/mailman/listinfo/perldav</p> <h2>INSTALLATION</h2>
<p>dave is installed to /usr/local/bin by default when you install the PerlDAV library. See http://www.webdav.org/perldav/ for installation details of PerlDAV.</p> <h2>WHAT PLATFORMS WILL IT WORK ON?</h2>
<p>dave is pure perl so only needs Perl5.003 (or later) and the &quot;PerlDAV&quot; library to be installed.</p>
<p>I have not ported dave to Windows but would like somebody to have a shot at it.</p> <h2>SEE ALSO</h2>
<p>The &quot;PerlDAV&quot; perl API at http://www.webdav.org/perldav/ or by typing &quot;perldoc HTTP::DAV&quot; on your command line.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>This module is Copyright (C) 2001 by</p>

<pre>    Patrick Collins
    G03 Gloucester Place, Kensington
    Sydney, Australia
    Email: pcollins@cpan.org
    Phone: +61 2 9663 4916
</pre>
<p>All rights reserved.</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>MAINTAINER</h2>
<p>Cosimo Streppone, &lt;cosimo@cpan.org&gt;</p>

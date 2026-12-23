---

title: "xdg-mime(1)"
name: "xdg-mime"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-mime/"
description: "xdg-mime – command line tool for querying information about file type handling and adding descriptions for new file types"
---

<p>xdg-mime – command line tool for querying information about file type handling and adding descriptions for new file types</p> <h2>SYNOPSIS</h2>
<p>xdg-mime query {filetype FILE | default mimetype}</p><pre><code>xdg-mime default application
  mimetype(s)</code></pre><p>xdg-mime install [--mode mode] [--novendor] mimetypes-file</p><p>xdg-mime uninstall [--mode mode] mimetypes-file</p><p>xdg-mime {--help | --manual | --version}</p><h2>DESCRIPTION</h2>
<p>The xdg-mime program can be used to query information about file types and to add descriptions for new file types.</p> <h2>COMMANDS</h2>
<p>query file</p>
<p>Returns the file type of <i>FILE</i> in the form of a MIME type.</p><p>Please note that <i>FILE</i> names starting with a - will be rejected, this can be mitigated:</p>

<p>•Pass absolute paths, i.e. by using <b>realpath</b> as a preprocessor.</p>

<p>•Prefix known relative filepaths with a “./”. For example using sed -E 's|^[^/]|./\0|' as a preprocessor.</p>
<p>The <i>query file</i> option is for use inside a desktop session only. It is not recommended to use xdg-mime query file as root.</p> <p>query default</p>
<p>Returns the default application that the desktop environment uses for opening files of type <i>mimetype</i>. The default application is identified by its *.desktop file.</p><p>The value returned by this command may or may not match the application launched by <b>xdg-open</b> as <b>xdg-open</b> hands over to desktop specific openers most of the time which may implement their own logic.</p>
<p>The <i>query default</i> option is for use inside a desktop session only. It is not recommended to use xdg-mime query default as root.</p> <p>default</p>
<p>Ask the desktop environment to make <i>application</i> the default application for opening files of type <i>mimetype</i>. An application can be made the default for several file types by specifying multiple mimetypes.</p><p><i>application</i> is the desktop file id of the application and has the form vendor-name.desktop. <i>application</i> must already be installed in the desktop menu before it can be made the default handler. The application's desktop file must list support for all the MIME types that it wishes to be the default handler for.</p>
<p>Requests to make an application a default handler may be subject to system policy or approval by the end-user. xdg-mime query can be used to verify whether an application is the actual default handler for a specific file type.</p>
<p><i>Security Note:</i> Never set a handler that will blindly execute code or commands from the file being handled. Such behaviour will sooner than later lead to unintended code execution i.e. through a curious user trying to inspect a freshly downloaded file but running it by accident.</p>
<p>Keeping opening and executing separate actions helps with people protecting themselves from malware, the default handler is an opener, not a runner.</p>
<p>The <i>default</i> option is for use inside a desktop session only. It is not recommended to use xdg-mime default as root.</p> <p>install</p>
<p>Adds the file type descriptions provided in <i>mimetypes-file</i> to the desktop environment. <i>mimetypes-file</i> must be a XML file that follows the freedesktop.org Shared MIME-info Database specification and that has a mime-info element as its document root. For each new file type one or more icons with name <i>type</i>-<i>subtype</i> must be installed with the <b>xdg-icon-resource</b> command in the <i>mimetypes</i> context. For example the filetype application/vnd.oasis.opendocument.text requires an icon named application-vnd.oasis.opendocument.text to be installed (unless the file type recommends another icon name).</p>
<p>uninstall</p>
<p>Removes the file type descriptions provided in <i>mimetypes-file</i> and previously added with <b>xdg-mime install</b> from the desktop environment. <i>mimetypes-file</i> must be a XML file that follows the freedesktop.org Shared MIME-info Database specification and that has a mime-info element as its document root.</p> <h2>OPTIONS</h2>
<p><b>--mode</b> <i>mode</i></p>
<p><i>mode</i> can be <i>user</i> or <i>system</i>. In user mode the file is (un)installed for the current user only. In system mode the file is (un)installed for all users on the system. Usually only root is allowed to install in system mode.</p><p>The default is to use system mode when called by root and to use user mode when called by a non-root user.</p> <p><b>--novendor</b></p>
<p>Normally, xdg-mime checks to ensure that the <i>mimetypes-file</i> to be installed has a proper vendor prefix. This option can be used to disable that check.</p><p>A vendor prefix consists of alpha characters ([a-zA-Z]) and is terminated with a dash (&quot;-&quot;). Companies and organizations are encouraged to use a word or phrase, preferably the organizations name, for which they hold a trademark as their vendor prefix. The purpose of the vendor prefix is to prevent name conflicts.</p> <p><b>--help</b></p>
<p>Show command synopsis.</p>
<p><b>--manual</b></p>
<p>Show this manual page.</p>
<p><b>--version</b></p>
<p>Show the xdg-utils version information.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>xdg-mime honours the following environment variables:</p>
<p>XDG_UTILS_DEBUG_LEVEL</p>
<p>Setting this environment variable to a non-zero numerical value makes xdg-mime do more verbose reporting on stderr. Setting a higher value increases the verbosity.</p>
<p>XDG_UTILS_INSTALL_MODE</p>
<p>This environment variable can be used by the user or administrator to override the installation mode. Valid values are <i>user</i> and <i>system</i>.</p> <h2>EXIT CODES</h2>
<p>An exit code of 0 indicates success while a non-zero exit code indicates failure. The following failure codes can be returned:</p>
<p><b>1</b></p>
<p>Error in command line syntax.</p>
<p><b>2</b></p>
<p>One of the files passed on the command line did not exist.</p>
<p><b>3</b></p>
<p>A required tool could not be found.</p>
<p><b>4</b></p>
<p>The action failed.</p>
<p><b>5</b></p>
<p>No permission to read one of the files passed on the command line.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xdg-icon-resource/">xdg-icon-resource</a></b>(1), <b><a href="/docs/linux/man/1-xdg-desktop-menu/">xdg-desktop-menu</a></b>(1), <b>Shared MIME database specification</b>[1], <b>MIME applications associations specification</b>[2]</p> <h2>EXAMPLES</h2> <pre>xdg-mime query filetype /tmp/foobar.png</pre> <p>Prints the MIME type of the file /tmp/foobar.png, in this case image/png</p>
 <pre>xdg-mime query default image/png</pre> <p>Prints the .desktop filename of the application which is registered to open PNG files.</p>
 <pre>xdg-mime install shinythings-shiny.xml</pre> <p>Adds a file type description for &quot;shiny&quot;-files. &quot;shinythings-&quot; is used as the vendor prefix. The file type description could look as follows.</p>
 <pre>shinythings-shiny.xml:
&lt;?xml version=&quot;1.0&quot;?&gt;
&lt;mime-info xmlns='http://www.freedesktop.org/standards/shared-mime-info'&gt;
  &lt;mime-type type=&quot;text/x-shiny&quot;&gt;
    &lt;comment&gt;Shiny new file type&lt;/comment&gt;
    &lt;glob pattern=&quot;*.shiny&quot;/&gt;
    &lt;glob pattern=&quot;*.shi&quot;/&gt;
  &lt;/mime-type&gt;
&lt;/mime-info&gt;</pre> <p>An icon for this new file type must also be installed, for example with:</p>
 <pre>xdg-icon-resource install --context mimetypes --size 64 shiny-file-icon.png text-x-shiny</pre>  <h2>AUTHORS</h2>
<p><b>Kevin Krammer</b></p>
<p>Author.</p>
<p><b>Jeremy White</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Shared MIME database specification</dd>
</dl>
<p>http://www.freedesktop.org/wiki/Specifications/shared-mime-info-spec/</p>
<dl> 
<dt> 2.</dt> 
<dd>MIME applications associations specification</dd>
</dl>
<p>http://www.freedesktop.org/wiki/Specifications/mime-apps-spec/</p>

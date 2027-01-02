---
title: "webmlmd(1)"
name: "webmlmd"
section: "1"
letter: "w"
url: "/docs/linux/man/1-webmlmd/"
description: "webmlmd – WebMLM interface to couriermlm"
---

<p>webmlmd – WebMLM interface to couriermlm</p> <h2>SYNOPSIS</h2>
<p>cp /usr/lib/courier/courier/webmail/webmlm /var/www/cgi-bin</p><p>webmlmd {[start] | [restart] | [stop]} {/etc/courier/webmlmrc}</p><h2>DESCRIPTION</h2>
<p>WebMLM is a service that offers an alternative web-based access to some <b>couriermlm</b> commands, as an alternative to submitting them via E-mail.</p>
<p>At this time, WebMLM implements requests to subscribe and unsubscribe from the mailing list, and configuration of basic mailing list settings.</p>
<p>Before configuring WebMLM, the mailing list must be set up using <b>couriermlm</b>(1). WebMLM is not a separate application, it is an add-on to <b>couriermlm</b>. WebMLM will not work correctly until the mailing list is fully configured, and all .courier files, that correspond to this list, are installed.</p> <h2>OVERVIEW</h2>
<p>WebMLM consists of three parts:</p>

<p>•A configuration file, (default: /etc/courier/webmlmrc) that enumerates all <b>couriermlm</b>-created mailing list directories for which WebMLM will offer its services (a single instance of WebMLM can support multiple mailing list directories). The configuration file also specifies the name of a local filesystem socket (a named pipe) where <b>webmlm</b> and <b>webmlmd</b> programs talk to each other, and several other configuration parameters.</p>

<p>•<b>webmlmd</b> is a background daemon process that reads the configuration file, creates the communication socket specified by the configuration file, and listens for web requests.</p>

<p>•<b>webmlm</b> is a small stub program which must be installed as a script in Apache http server's cgi-bin directory. Apache runs the script to process every request received from a web client/browser. <b>webmlm</b> reads web browser's request, reads the configuration file, opens the communication socket file specified in the configuration file, sends the request to the <b>webmlmd</b> daemon process, and waits for <b>webmlmd</b>'s response, which is forwarded to the web browser/client.</p>
<p><br/>
<b>Note</b>
<br/>
<b>webmlm</b> is originally installed in the /usr/lib/courier/courier/webmail directory, and must be manually copied to Apache's cgi-bin directory. Most installable Courier packages (including the Courier RPM package built using its default RPM build script) have a separate subpackage that installs <b>webmlm</b> directly into the cgi-bin directory. Installing the subpackage is all that's needed in those cases.</p> <p>Use the following process to web-enable <b>couriermlm</b>-managed mailing lists:</p>

<p>1.Configure the LISTNAME, LISTDESCR, LISTPW and URL <b>couriermlm</b> list options.</p>

<p>2.Set up the webmlmrc configuration file.</p>

<p>3.Start <b>webmlmd</b>, and arrange start it automatically during the system boot.</p>

<p>4.Install <b>webmlm</b> in your web server's cgi-bin directory.</p> <h2>CONFIGURE COURIERMLM LIST OPTIONS</h2>
<p>Use the “<b>couriermlm</b> set <i>directory</i> <i>name</i>=<i>value</i>” command, for each <b>couriermlm</b> list <i>directory</i> to set the following settings:</p>
<p>LISTNAME</p>
<p>The mailing list's short title, or caption. Example: “The courier-users mailing list”.</p>
<p>LISTDESCR</p>
<p>This is a longer, more verbose description of this mailing list. This setting is displayed, as raw HTML, on the list's main page. This is an optional setting.</p>
<p>URL</p>
<p>The URL to the main page for this mailing list. You'll need to figure out what this URL should be set to by planning ahead where <b>webmlm</b> gets installed, in the last step in this installation process.</p><p>After installing <b>webmlm</b> in Apache's cgi-bin directory, the URL for the <b>webmlm</b> command would probably be something like “http://<i>servername</i>/cgi-bin/webmlm”. The list's URL is the name of the list's directory appended to <b>webmlm</b>'s URL.</p>
<p>For example, if the <b>couriermlm</b> mailing list directory is /var/lists/devel-list, its URL <i>MUST</i> be “http://<i>servername</i>/cgi-bin/webmlm/devel-list”.</p> <p>LISTPW</p>
<p>This is the password to the mailing list administration screen. The password must be set using the <b>couriermlm</b> command.</p>
<p><br/>
<b>Note</b>
<br/>
We are not talking military-grade security, here! Do not recycle sensitive passwords for this purpose. The password is saved, in plain text, in the options file in the mailing list directory. You should consider removing the world read and execute permissions on the mailing list directory. Changing the permissions on the options file is ineffective, it will be restored the next time any configuration setting is changed.</p><p>Furthermore, authorization for the administration screen is provided by storing the list password in a browser cookie, which also gets transmitted over the network, in the clear. Consider using SSL with <b>webmlmd</b>.</p>
<p>This is a simple password-based implementation. High levels of security require a lot of care to set up, and are usually somewhat complicated to implement and manage. Keep that in mind.</p>
 <p>Put apostrophes around each option setting when running <b>couriermlm</b>. Most of these configuration settings (especially LISTDESCR) contain special shell characters and must be quoted.</p> <h2>SETTING UP THE WEBMLMRC CONFIGURATION FILE</h2>
<p>A default <b>webmlmd</b> configuration file is installed as /etc/courier/webmlmrc. The file contains a description of each required configuration setting. Briefly:</p>
<p>PORT</p>
<p>The filesystem socket port file. This is a local filesystem socket that's used to process web requests. The directory that contains the filesystem socket must either be owned by the same userid that owns the <b>couriermlm</b> mailing list directory, or <b>webmlmd</b> must be started as root (in the next step of this installation process). The default /etc/courier/webmlmrc configuration file sets the filesystem socket file to a Courier directory that's only writable by root, so <b>webmlmd</b> needs to be started by root, in the step step, in the default configuration.</p><p>Additionally, the filesystem socket port file must be accessible by the userid that executes web cgi-bin scripts. This is the nobody user, in Apache's default configuration.</p> <p>LISTS</p>
<p>A colon-separated list of <b>couriermlm</b> mailing list directories, as absolute paths. A single instance of WebMLM is capable of handling multiple lists, provided that:</p>
<p>1.The names of all mailing list directories, the last components of all directories, are unique.</p>

<p>2.All mailing list directories are owned by the same userid and groupid.</p>
<p>Otherwise, multiple, separate instances of WebMLM must be set up.</p> <h2>STARTING WEBMLMD</h2>
<p>The following command starts <b>webmlmd</b>:</p>
 <pre>webmlmd start <i>configfile</i></pre> <p>This command should be added to your system start up script (replacing <i>configfile</i> with the absolute pathname to the configuration file).</p>

<p><br/>
<b>Note</b>
</p><p>Most installable Courier packages (including the Courier RPM package built using its default RPM build script) install a system startup script. The script invokes the appropriate magical incantation if the configuration file (/etc/courier/webmlmrc) has a non-empty LISTS setting. Initially, LISTS is empty and nothing happens. Once the mailing list directories are defined, the startup script will take care of starting <b>webmlmd</b>.</p>
 <p>The <b>webmlmd</b> command returns immediately, it continues to run as a background daemon process). To stop the daemon process:</p>
 <pre>webmlmd stop <i>configfile</i></pre> <p>As mentioned previously, <b>webmlmd</b> must be either invoked as root, or under the same userid that owns the mailing list directories, provided that <b>PORT</b>'s directory is writable by the userid.</p> <h2>INSTALLING WEBMLM</h2>
<p>Install the <b>webmlm</b> program by either manually copying it from the /usr/lib/courier/courier/webmail directory to your Apache's cgi-bin directory. Most pre-built Courier packages typically do not have a /usr/lib/courier/courier/webmail directory, but have have an optional subpackage that installs <b>webmlm</b> directly into the cgi-bin directory</p> <h2>MULTIPLE WEBMLM INSTANCES</h2>
<p>Sometimes, very specialized environments may require multiple instances of WebMLM. For example, to support mailing list directories that are owned by different userids. This may not be supported by most generic, pre-built, Courier packages, and must be done manually.</p> <h3>Install multiple copies of webmlm</h3>
<p>Make separate copies of the <b>webmlm</b> program, one for each instance of WebMLM. Install them all in your web server's cgi-bin directory. This can be done with soft or hard links, but there must be separate instances of <b>webmlm</b>.</p>
<p>Each instance of <b>webmlm</b> reads a configuration file whose name is formed by appending “rc” to the command, and looking for the file in /etc/courier. For example, the unmodified <b>webmlm</b> reads /etc/courier/webmlmrc. If a second copy named <b>webmlm2</b> exists, it will read /etc/courier/webmlm2rc.</p>
<p>Additionally, the optional <b>WEBMLMRC_DIR</b> environment variable overrides the /etc/courier portion of the configuration filename. If <b>webmlm</b> finds that this environment variable is set, its contents replace the “/etc/courier” portion. For example, a <b>webmlm</b> that reads “/etc/lists” from <b>WEBMLMRC_DIR</b> will open the /etc/lists/webmlmrc configuration file. Similarly, if its own name, in the web server's script directory, is <b>webmlm2</b>, it will open /etc/lists/webmlm2rc.</p>
<p>Use Apache's “SetEnv” directory to set environment variables:</p>
 <pre>SetEnv WEBMLMRC_DIR /etc/lists</pre> <p>Use whatever mechanism makes sense for you to arrange a unique configuration file for each copy of the <b>webmlm</b> command.</p> <h2>SEE ALSO</h2>
<p><b></b><b>couriermlm</b>(1)[1]</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd> <p> <br/> <b>couriermlm</b>(1)</p>  </dd>
</dl>
<p>https://www.courier-mta.org/couriermlm.html</p>

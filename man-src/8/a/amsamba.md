---
title: "amsamba(8)"
name: "amsamba"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amsamba/"
description: "amsamba – Amanda Application to interface with smbclient"
---

<p>amsamba – Amanda Application to interface with smbclient</p> <h2>DESCRIPTION</h2>
<p>Amsamba is an Amanda Application API script. It should not be run by users directly. It uses smbclient to backup and restore data.</p>
<p>The <b>diskdevice</b> in the disklist (DLE) must have the form '//CIFSHOST/SHARE/SUBDIR' where CIFSHOST is the CIFS host containing the data to be backed up, SHARE is the share to connect, and subdir is the subdirectory to backup. '/subdir' can be ommited, in which case the complete share is archived.</p>
<p>Unlike most applications, amsamba backs up and restores data located on a different system from that where amsamba itself runs. The host containing the data is the CIFS host. In practice, amsamba is usually run on the same system as the Amanda server, with a DLE like</p>

<pre>localhost &quot;//CIFSHOST/SHARENAME&quot; amsamba-dumptype</pre>
<p>Include or exclude can be used, but not both. The path for 'exclude list' or 'include list' must be absolute path on the CIFS host. The estimate calculates the complete size of the share, without regard for include or exclude directives. It will be larger than the actual dump if you use include or exclude. Using 'estimate server' in the dumptype could give better estimate.</p> <h2>PROPERTIES</h2>
<p>This section lists the properties that control amsamba's functionality. See <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7) for information on application properties and how they are configured.</p>
<p>SMBCLIENT-PATH</p> <p>The path to the smbclient binary. The default is set when Amanda is built by the --with-smbclient configure option.</p> <p>GNUTAR-PATH</p> <p>The path to the gnutar binary. The default is set when Amanda is built by the --with-gnutar configure option. gnutar is used to create the index.</p> <p>AMANDAPASS</p> <p>Location of the amandapass file, defaulting to &quot;$CONFIG_DIR/amandapass&quot;. Relative pathnames are relative to the configuration directory, &quot;$CONFIG_DIR/&lt;config&gt;&quot;. Note that this file is located on the client, not on the server. The format of the file is as follow:</p>
<pre>  Sharename User%Password Domain</pre>
<p>Sharename is '//HOST/SHARE' without the SUBDIR. Sharename can be quoted, it can be '*' to match all share, it can be '//pc-host/*' to match all share on pc-host. User is the username use to connect to the share. Password is the password use to connect to the share. '%Password' is optional if the user can connect to the share without password. 'User%Password' is optional, the user 'guest' without password is use to connect to the share. Domain is optional. Example:</p>
<pre>  //another-pc/share otheruser%otherpw domain
  //another-pc/share otheruser%otherpw
  //another-pc/share myuser mydomain
  //another-pc/share myuser
  //another-pc/share</pre> <p>ALLOW-ANONYMOUS</p> <p>This username without password is used to connect to the share if no matching entry is found in the amandapass file.</p> <p>DIRECTORY</p> <p>For restore command only, the data is recoved in that directory. Must be a unix path for &quot;tar&quot; RECOVER-MODE or a smb path for &quot;smb&quot; recover-MODE.</p> <p>RECOVER-MODE</p> <p>&quot;tar&quot; or &quot;smb&quot;, default to &quot;tar&quot;. If &quot;tar&quot;, the data is recovered on the local machine, If &quot;smb&quot;, the data is recovered on the smb client machine.</p> <p>REGEX-MATCH</p> <p>If set to &quot;YES&quot;, amsamba use the 'r' tarmode which uses regex to do the include and exclude pattern matching, it can be slow.</p> <h2>INCLUDE AND EXCLUDE LISTS</h2>
<p>This application supplies exclude lists via the <b>smbclient</b> <b>-TX</b> option. Normal shell-style wildcard expressions, using * and ?, are not supported. All expressions are matched only from the base directory of the DLE. Expressions that match a directory may have a leading or trailing &quot;/&quot;. Example expressions:</p>

<pre>  ./temp-files           # exclude top-level dir &quot;temp-files&quot; entirely
  ./temp-files/          # same
  /temp-files            # same
  temp-files             # same
  ./temp-files/*         # BAD: does nothing
  *.iso                  # BAD: does nothing
  proxy/local/cache      # exclude &quot;cache&quot; in dir &quot;proxy/local&quot;</pre>
<p>Include lists are supported only if excludes are not given. They are handled via the <b>smbclient</b> <b>-TI</b> option. Include matching is identical to the exclude matching described above.</p> <h2>EXAMPLE</h2>
<pre>  define application app_amsamba {
    property &quot;SMBCLIENT-PATH&quot; &quot;/usr/bin/smbclient&quot;
    property &quot;GNUTAR-PATH&quot; &quot;/bin/tar&quot;
    property &quot;AMANDAPASS&quot; /etc/amandapass&quot;
    property &quot;ALLOW-ANONYMOUS&quot; &quot;guest&quot;
  }</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>

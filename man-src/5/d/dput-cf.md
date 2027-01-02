---
title: "dput.cf(5)"
name: "dput-cf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dput-cf/"
description: "dput.cf – Debian package upload tool configuration file"
---

<p>dput.cf – Debian package upload tool configuration file</p> <h2>DESCRIPTION</h2>
<p>This manpage gives a brief overview of dput’s configuration file and the available options in it. dput is a tool to upload Debian packages to the archive.</p> <h2>FILES AND FORMAT</h2>
<p><b>dput</b> reads, in order, these files:</p>

<p>1.<i>/etc/dput.cf</i></p>

<p>2.<i>$XDG_CONFIG_HOME/dput/dput.cf</i>, or if that does not exist <i>~/.dput.cf</i></p>

<p>3.The file supplied via command line argument</p>
<p>By default <b>all</b> configuration file locations are parsed, and overlaid in a additive manner. This way both, entire profiles and actual settings within a profile is inherited from any parent location defining a key within the current scope.</p>
<p>dput.cf consists of different groups of configuration options, one for each host where you want to be able to upload packages. Hosts are defined using an identifier header with a short name for the host, enclosed in square brackets. Note that only if multiple such headers are encountered in the configuration, only the group following the last header is considered. This is done to avoid confusion when overriding a global configuration file with a user-specific one. There’s a special identifier, [DEFAULT], which holds default parameters for all the hosts. The defaults can be overridden by redefining them again in each host section.</p> <h3>SUPPORTED KEYS</h3>
<p>These keys are supported in dput.cf files. For their meaning refer to <b>dput(5)</b>.</p>
<p><b>allow_dcut</b>, <b>allow_unsigned_uploads</b>, <b>allowed_distributions</b>, <b>default_host_main</b>, <b>default_keyid</b>, <b>fqdn</b>, <b>distributions</b>, <b>hash</b>, <b>incoming</b>, <b>method</b>, <b>login</b>, <b>passive_ftp</b>, <b>post_upload_command</b>, <b>pre_upload_command</b>, <b>run_lintian</b>.</p> <h3>UNSUPPORTED LEGACY KEYS</h3>
<p>These keys known and understood to the original dput implementation are not understood by dput-ng:</p>
<p><b>delayed</b></p>
<p>This key is not supported. Use the <i></i><b>--delayed</b> switch from the command line, or set <b>incoming</b> to the actual delayed directory if you really rely on this key.</p>
<p><b>run_dinstall</b></p>
<p>Not supported. Please submit a post-upload hook if you’d like to run <b>dinstall</b>.</p>
<p><b>check_version</b></p>
<p>Not supported.</p>
<p><b>progress_indicator</b></p>
<p>Not supported yet.</p>
<p><b>scp_compress</b></p>
<p>SCP compression is enabled by default. This is, however not configurable currently.</p>
<p><b>ssh_config_options</b></p>
<p>Not supported. Please switch to the <i>sftp</i> method which supports your options from <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)</b> natively.</p> <h3>UNSUPPORTED KEYS</h3>
<p>These keys are not supported in old-style configuration files. However, their values are inherited from their new-style defaults. See <b>dput(5)</b> for details:</p>
<p><b>default_keyid</b>, <b>hooks</b>, <b>interface</b>, <b>meta</b>, <b>full_upload_log</b>.</p> <h2>BUGS</h2>
<p>Please send bug reports to the author.</p> <h2>FILES</h2>
<p><i>/etc/dput.cf</i></p>
<p>global dput configuration file</p>
<p><i>$XDG_CONFIG_HOME/dput/dput.cf</i> or <i>~/.dput.cf</i></p>
<p>peruser dput configuration file</p> <h2>AUTHOR</h2>
<p>dput was originally written by Christian Kurz. Updated by Thomas Viehmann &lt;tv@beamnet.de&gt;. dput-ng does not re-use notable portions of code, but was heavily inspired by its behavior. Much appreciated.</p>
<p>dput-ng was originally written by Arno Töll &lt;arno(a)debian.org&gt; and Paul Richard I by the Grace of God of the United Kingdom of Debian and Ubuntu and of his other realms and territories King Head of the Fluxbox Window Manager Defender of the Faith Tagliamonte &lt;paultag(a)debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>dput(1)</b>, <b>dput(5)</b></p> <h2>COPYING</h2>
<p>Copyright © 2012 dput-ng authors. Free use of this software is granted under the terms of the GNU General Public License (GPL) Version 2 or later.</p>

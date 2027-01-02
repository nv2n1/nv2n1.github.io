---
title: "gereal-generator(8)"
name: "gereal-generator"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gereal-generator/"
description: "gereal-generator – systemd generator for gereal serial console sessions"
---

<p>gereal-generator – systemd generator for gereal serial console sessions</p> <h2>SYNOPSIS</h2>
<pre><code>gereal-generator unitdir runtime-dir sysconf-dir</code></pre><h2>DESCRIPTION</h2>
<p><b>gereal-generator</b> is a systemd generator used by <b>gereal</b>(8) to dynamically generate systemd service units for serial console sessions defined in <b>gereal.conf</b>(5).</p>
<p>The generator is invoked automatically by systemd at boot time and whenever <b>systemctl daemon-reload</b> is executed. It is not intended to be run manually by users.</p>
<p>For each configured session, the generator creates a corresponding systemd service unit that starts and supervises a detached GNU screen session.</p>

<p>gereal-generator implements <b><a href="/docs/linux/man/7-systemd-generator/">systemd.generator</a></b>(7).</p>
 <h2>OPERATION</h2>
<p>On invocation, <b>gereal-generator</b> reads the configuration file <i>/etc/gereal/gereal.conf</i>.</p>
<p>For each session defined in the configuration, a systemd service unit named:</p>

<p><b>gereal-</b><i>session</i><b>.service</b></p>
<p>is generated in the generator output directory.</p>
<p>If a session has <b>enable: true</b> set in the configuration, the generator also creates the necessary symlink so the unit is started automatically as part of <b>multi-user.target</b>.</p>
 <h2>GENERATED UNITS</h2>
<p>The generated units have the following properties:</p>

<dl> 
<dt>•</dt> 
<dd>They are system-level services.  </dd> 
<dt>•</dt> 
<dd>They run <b>screen</b> in detached mode, creating a screen session named <b>gereal:</b><i>session</i><b>.</b>  </dd> 
<dt>•</dt> 
<dd>They run under the configured <b>User</b> and <b>Group .</b>  </dd> 
<dt>•</dt> 
<dd>They are restarted automatically if the screen process exits.  </dd> 
<dt>•</dt> 
<dd>They log session start events via <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1).  </dd>
</dl> <h2>VALIDATION</h2>
<p>The generator performs basic validation before generating units.</p>
<p>Units are not generated if:</p>

<dl> 
<dt>•</dt> 
<dd>The configuration file cannot be read or parsed.  </dd> 
<dt>•</dt> 
<dd>Required session fields are missing.  </dd> 
<dt>•</dt> 
<dd>The configured user or group does not exist on the system.  </dd>
</dl>
<p>In these cases, an error is written to standard error and the generator exits with status 0, as required for systemd generators.</p>
 <h2>SCREEN CONFIGURATION</h2>
<p>By default, screen is started using:</p>

<p><i>/etc/gereal/screenrc</i></p>
<p>If a file named:</p>

<p><i>/etc/gereal/screenrc-&lt;session&gt;</i></p>
<p>exists, it is used instead for that session.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SYSTEMD_GENERATOR_OUTPUT</b></dt> 
<dd>If set, specifies the directory into which generated units are written. Otherwise, the default systemd generator directory is used.  </dd> 
<dt><b>DEBUG</b></dt> 
<dd>If set to any value, enables debug output from the generator.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The generator always exits with status 0 unless invoked incorrectly. This ensures that system boot is not interrupted.</p>
 <h2>SECURITY CONSIDERATIONS</h2>
<p>The generator creates services that run serial consoles under specified users and groups. Access to serial devices often implies privileged access to connected hardware.</p>
<p>Administrators should ensure that device permissions, users, and groups are configured appropriately.</p>
<p>Enabling multiuser access or setuid root on <b>screen</b> has additional security implications and should be carefully reviewed.</p>
 <h2>SEE ALSO</h2>
<p><b>gereal.conf</b>(5), <b>gerealctl</b>(1), <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1), <b><a href="/docs/linux/man/7-systemd-generator/">systemd.generator</a></b>(7), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Marc Haber &lt;mh+debian-packages@zugschlus.de&gt;</p>

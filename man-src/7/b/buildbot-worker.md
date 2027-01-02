---
title: "buildbot-worker(7)"
name: "buildbot-worker"
section: "7"
letter: "b"
url: "/docs/linux/man/7-buildbot-worker/"
description: "buildbot-worker – worker instances creation, upgrade and management"
---

<p>buildbot-worker – worker instances creation, upgrade and management</p> <h2>DESCRIPTION</h2>
<p>Buildbot worker instances are located under individual folders in <i>/var/lib/buildbot/workers</i>. This manual explains how to manage them.</p> <h2>CREATION</h2>
<p>To create a new Buildbot worker instance named <i>$NAME</i>, use the following commands:</p>
 <pre>buildbot-worker create-worker \
	/var/lib/buildbot/workers/$NAME &lt;master&gt; &lt;name&gt; &lt;passwd&gt;
chown -R buildbot: /var/lib/buildbot/workers/$NAME</pre> <p>After which you may start the worker instance. Depending on the init system you use, this is done differently.</p> <h3>systemd</h3>
<p>To start the instance:</p>
 <pre>systemctl start buildbot-worker@$NAME.service</pre> <p>To enable automatic start on boot:</p>
 <pre>systemctl enable buildbot-worker@$NAME.service</pre> <p>If you want to tune the way the instance is started (e.g., to change the user that runs the process), you may use a systemd drop-in:</p>
 <pre>mkdir -p /etc/systemd/system/buildbot-worker@$NAME.service.d
editor /etc/systemd/system/buildbot-worker@$NAME.service.d/user.conf</pre> <p>With the following contents:</p>
 <pre>[Service]
User=my-user
Group=my-group</pre> <h3>sysvinit</h3>
<p>First, you need to edit <i>/etc/default/buildbot-worker</i> and configure your instance. The syntax is pretty self explanatory, but here is an example:</p>
 <pre># 1-enabled, 0-disabled
WORKER_ENABLED[1]=1
# short name printed on start/stop
WORKER_NAME[1]=&quot;$NAME&quot;
# user to run worker as
WORKER_USER[1]=&quot;buildbot&quot;
# basedir to worker (absolute path)
WORKER_BASEDIR[1]=&quot;/var/lib/buildbot/workers/$NAME&quot;
# buildbot-worker options
WORKER_OPTIONS[1]=&quot;&quot;
# prefix command, i.e. nice, linux32, dchroot
WORKER_PREFIXCMD[1]=&quot;&quot;</pre> <p>After which, you may start the instance:</p>
 <pre>service buildbot-worker start $NAME</pre> <p>By default, it will automatically start on boot.</p> <h2>UPGRADE</h2>
<p>When installing new versions, each worker instance is automatically restarted. No additional action is required.</p> <h3>upgrade from 0.8.x</h3>
<p>Since version 0.9.0 of Buildbot &quot;slave&quot;-based terminology is deprecated in favor of &quot;worker&quot;-based terminology.</p>
<p>If you are upgrading from a 0.8.x version, all old buildbot-slave instances in <i>/var/lib/buildbot/slaves</i> must be manually migrated. The simplest way of doing that is to create new workers re-using the same <i>&lt;master&gt;</i>, <i>&lt;name&gt;</i> and <i>&lt;passwd&gt;</i> arguments. See the <b>CREATION</b> section of this manual for more details.</p>
<p>Once migrated, you may safely delete the old &quot;slave&quot; directory:</p>
 <pre>rm -rf /var/lib/buildbot/slaves/$NAME</pre> <h2>FILES</h2>
<p><i>/var/lib/buildbot/workers/$NAME</i></p>
<p>Working directory for the <i>$NAME</i> Buildbot worker instance.</p>
<p><i>/etc/systemd/system/buildbot-worker@$NAME.service.d</i></p>
<p>Directory containing customization drop-ins for the <i>$NAME</i> Buildbot worker instance service.</p>
<p><i>/etc/default/buildbot-worker</i></p>
<p>The worker instances services definition for sysvinit users.</p> <h2>SEE ALSO</h2>
<p><b>buildbot-worker</b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a></b>(5), <b><a href="/docs/linux/man/8-service/">service</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Robin Jarry &lt;robin@jarry.cc&gt;</p>

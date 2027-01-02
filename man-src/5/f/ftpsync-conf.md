---
title: "ftpsync.conf(5)"
name: "ftpsync-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-ftpsync-conf/"
description: "ftpsync.conf – Configuration for ftpsync"
---

<p>ftpsync.conf – Configuration for ftpsync</p> <h2>DESCRIPTION</h2>
<p><b>ftpsync</b> is part of the ftpsync suite for mirroring Debian and Debian-like repositories of packages. As there are way too many mirrors of Debian to populate them all from the machine that generates the archive (“ftp-master”), mirrors are organized in a tree-shaped hierarchy. Thus, every mirror has exactly one upstream from which it syncs, and each mirror can have any number of downstreams which in turn sync from it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>MIRRORNAME</b></dt> 
<dd>Mirrorname. This is used for things like the trace file name and should always be the full hostname of the mirror.</dd>
</dl> <p>Default: <b>$(hostname -f)</b></p> <dl> 
<dt><b>TO</b></dt> 
<dd>Destination of the mirrored files. Should be an empty directory. CAREFUL, this directory will contain the mirror. Everything else that might have happened to be in there WILL BE GONE after the mirror sync!</dd>
</dl> <p>Default: <b>/srv/mirrors/debian/</b></p> <dl> 
<dt><b>MAILTO</b></dt> 
<dd>The script can send logs (or error messages) to a mail address. If this is unset it will default to the current user.</dd>
</dl> <p>Default: <b>$LOGNAME</b></p> <dl> 
<dt><b>HUB</b></dt> 
<dd>Do we have leaf mirror to signal we are done and they should sync? If so set it to true and make sure you configure runmirrors.mirrors and runmirrors.conf for your need.</dd>
</dl> <p>Default: <b>false</b></p> <h3>Connection options</h3>
<dl> 
<dt><b>RSYNC_HOST</b></dt> 
<dd>The host we mirror from.</dd> 
<dt><b>RSYNC_PATH</b></dt> 
<dd>The upstream name of the rsync share.</dd>
</dl> <p>You can find out what share names your upstream mirror supports by running rsync YOURUPSTREAMSERVER:: (You might have to export RSYNC_USER/RSYNC_PASSWORD for this to work)</p>
<p>Default: <b>debian</b></p> <dl> 
<dt><b>RSYNC_USER</b></dt> 
<dd>In case we need a user to access the rsync share at our upstream host</dd> 
<dt><b>RSYNC_PASSWORD</b></dt> 
<dd>If we need a user we also need a password</dd> 
<dt><b>RSYNC_TRANSPORT</b></dt> 
<dd>Set to select the transport used for rsync.</dd>
</dl> <dl> 
<dt><b>ssh</b></dt> 
<dd>Use rsync daemon over SSH. This requires a <b>rsyncd.conf</b> on the server. Additional options for the ssh client should be configured in <b>ssh_config</b>.</dd> 
<dt><b>ssl</b></dt> 
<dd>Use rsync daemon over SSL. This requires a SSL wrapper (e.g. stunnel) for the rsync daemon on the server. See the other <b>RSYNC_SSL</b> options below.</dd>
</dl> <dl> 
<dt><b>RSYNC_SSL_PORT</b></dt> 
<dd>Default: <b>1873</b></dd> 
<dt><b>RSYNC_SSL_CAPATH</b></dt> 
<dd>Default: <b>/etc/ssl/certs</b></dd> 
<dt><b>RSYNC_SSL_METHOD</b></dt> 
<dd>ftpsync can use either stunnel, stunnel-old, or socat to set up the encrypted tunnel.</dd>
</dl> <dl> 
<dt><b>stunnel</b></dt> 
<dd>requires at least stunnel version 5.15 built aginst openssl 1.0.2 or later such that the stunnel build supports the checkHost service-level option. This will cause stunnel to verify both the peer certificate’s validity and that it’s actually for the host we wish to connect to.</dd> 
<dt><b>stunnel-old</b></dt> 
<dd>will skip the checkHost check. As such it will connect to any peer that is able to present a valid certificate, regardless of which name it is made out to.</dd> 
<dt><b>socat</b></dt> 
<dd>will verify the peer certificate name only starting with version 1.7.3 (Debian 9.0).</dd>
</dl>
<p>To test if things work, you can run:</p>
<p><b>rsync -e `bin/rsync-ssl-tunnel -m socat -p 1873 -C</b> <b>/etc/ssl/certs' SERVER::</b></p>
<p>Default: stunnel</p> <dl> 
<dt><b>RSYNC_PROXY</b></dt> 
<dd>You may establish the connection via a web proxy by setting the environment variable <b>RSYNC_PROXY</b> to a hostname:port pair pointing to your web proxy. Note that your web proxy’s configuration must support proxy connections to port 873.</dd>
</dl> <h3>Mirror information options</h3>
<p>These options add informations about the mirror to a publicly accessible file.</p>
<dl> 
<dt><b>INFO_MAINTAINER</b></dt> 
<dd>Groups and people responsible for this mirror. These contacts are used to report irregularities and problems with the mirror. They must actually accept mail.</dd>
</dl> <p>Example: <b>INFO_MAINTAINER=“Admins </b><a href="mailto:admins@example.com">admins@example.com</a>, Person <a href="mailto:person@example.com">person@example.com</a>”</p> <dl> 
<dt><b>INFO_SPONSOR</b></dt> 
<dd>Organizations sponsoring this mirror.</dd>
</dl> <p>Example: <b>INFO_SPONSOR=“Example </b><a href="https://example.com">https://example.com</a>”</p> <dl> 
<dt><b>INFO_COUNTRY</b></dt> 
<dd>The ISO 3361-1 code of the country hosting this mirror.</dd>
</dl> <p>Example: <b>INFO_COUNTRY=DE</b></p> <dl> 
<dt><b>INFO_LOCATION</b></dt> 
<dd>The location this mirror is hosted in.</dd>
</dl> <p>Example: <b>INFO_LOCATION=“Example”</b></p> <dl> 
<dt><b>INFO_THROUGHPUT</b></dt> 
<dd>Available throughput for this mirror per second.</dd>
</dl> <p>Example: <b>INFO_THROUGHPUT=10Gb</b></p> <h3>Include and exclude options</h3>
<p>These options can be used to include or exclude specified architectures or other files from the mirror.</p>
<p><b>Notice: the source architecture needs to be included on an</b> <b>official/public mirror!</b></p>
<dl> 
<dt><b>ARCH_INCLUDE</b></dt> 
<dd>If you want to include only a subset of architectures, this is for you. Use as space seperated list of architectures in the archive you are mirroring from, “source” counts as architecture.</dd>
</dl> <p>Architecture “all” will be included automatically if one binary architecture is included.</p>
<p>Mutually exclusive with <b>ARCH_EXCLUDE</b>.</p>
<p>Example: <b>ARCH_INCLUDE=“amd64 i386 source”</b></p> <dl> 
<dt><b>ARCH_EXCLUDE</b></dt> 
<dd>If you want to exclude an architecture, this is for you. Use as space seperated list of architectures in the archive you are mirroring from, “source” counts as architecture.</dd>
</dl> <p>Mutually exclusive with <b>ARCH_INCLUDE</b>.</p>
<p>Example: <b>ARCH_EXCLUDE=“alpha arm arm64 armel mipsel mips s390</b> <b>sparc”</b></p> <dl> 
<dt><b>EXCLUDE</b></dt> 
<dd>If you do want to exclude files from the mirror run, put –exclude statements here. See <a href="/docs/linux/man/1-rsync/">rsync</a>(1) for the exact syntax, these are passed to rsync as written here. DO NOT TRY TO EXCLUDE ARCHITECTURES OR SUITES WITH THIS, IT WILL NOT WORK!</dd>
</dl> <h3>Log option</h3>
<dl> 
<dt><b>LOGDIR</b></dt> 
<dd>In which directory should logfiles end up.</dd>
</dl> <p>Default: <b>~/.local/log/ftpsync</b> in the package, <b>${BASEDIR}/log</b> otherwise</p> <dl> 
<dt><b>LOG</b></dt> 
<dd>Name of our own logfile.</dd>
</dl> <p>Note that ${NAME} is set by the ftpsync script depending on the way it is called. See README for a description of the multi-archive capability and better always include ${NAME} in this path.</p>
<p>Default: <b></b><b><i>L</i></b><b></b><b><i>O</i></b><b></b><b><i>G</i></b><b></b><b><i>D</i></b><b></b><b><i>I</i></b><b></b><b><i>R</i></b><b>/{NAME}.log</b></p> <dl> 
<dt><b>ERRORSONLY</b></dt> 
<dd>If you do want a mail about every single sync, set this to false Everything else will only send mails if a mirror sync fails.</dd>
</dl> <p>Default: <b>true</b></p> <dl> 
<dt><b>FULLLOGS</b></dt> 
<dd>If you want the logs to also include output of rsync, set this to true. Careful, the logs can get pretty big, especially if it is the first mirror run.</dd>
</dl> <p>Default: <b>false</b></p> <dl> 
<dt><b>LOGROTATE</b></dt> 
<dd>We do create three logfiles for every run. To save space we rotate them, this defines how many we keep</dd>
</dl> <p>Default: <b>14</b></p> <h3>Other options</h3>
<dl> 
<dt><b>LOCKTIMEOUT</b></dt> 
<dd>Timeout for the lockfile, in case we have bash older than v4 (and no /proc)</dd>
</dl> <p>Default: <b>3600</b></p> <dl> 
<dt><b>UIPSLEEP</b></dt> 
<dd>Number of seconds to sleep before retrying to sync whenever upstream is found to be updating while our update is running</dd>
</dl> <p>Default: <b>1200</b></p> <dl> 
<dt><b>UIPRETRIES</b></dt> 
<dd>Number of times the update operation will be retried when upstream is found to be updating while our update is running. Note that these are retries, so: 1st attempt + retries = total attempts</dd>
</dl> <p>Default: <b>3</b></p> <dl> 
<dt><b>TRACEHOST</b></dt> 
<dd>The local hostname to be written to the trace file.</dd>
</dl> <p>Default: <b>$(hostname -f)</b></p> <dl> 
<dt><b>RSYNC</b></dt> 
<dd>The rsync program</dd> 
<dt><b>RSYNC_EXTRA</b></dt> 
<dd>Extra rsync options as defined by the local admin. There is no default by ftpsync.</dd>
</dl> <p>Please note that these options are added to EVERY rsync call. Also note that these are added at the beginning of the rsync call, as the very first set of options. Please ensure you do not add a conflict with the usual rsync options as shown below.</p> <dl> 
<dt><b>RSYNC_BW</b></dt> 
<dd>limit I/O bandwidth. Value is KBytes per second, unset or 0 means unlimited</dd> 
<dt><b>RSYNC_OPTIONS</b></dt> 
<dd>Default rsync options every rsync invocation sees.</dd>
</dl> <p>BE VERY CAREFUL WHEN YOU CHANGE THIS OPTION, BETTER DON’T!</p>
<p>Default: See ftpsync script</p> <dl> 
<dt><b>RSYNC_OPTIONS1</b></dt> 
<dd>Options the first pass gets. We do not want the Packages/Source indices here, and we also do not want to delete any files yet.</dd>
</dl> <p>BE VERY CAREFUL WHEN YOU CHANGE THIS OPTION, BETTER DON’T!</p>
<p>Default: See ftpsync script</p> <dl> 
<dt><b>RSYNC_OPTIONS2</b></dt> 
<dd>Options the second pass gets. Now we want the Packages/Source indices too and we also want to delete files. We also want to delete files that are excluded.</dd>
</dl> <p>BE VERY CAREFUL WHEN YOU CHANGE THIS OPTION, BETTER DON’T!</p>
<p>Default: See ftpsync script</p> <dl> 
<dt><b>CALLBACKUSER</b>, <b>CALLBACKHOST</b>, <b>CALLBACKKEY</b></dt> 
<dd>The following three options are used in case we want to “callback” the host we got pushed from.</dd>
</dl> <h3>Hooks</h3>
<p>Hook scripts can be run at various places during the sync.</p>
<dl> 
<dt><b>HOOK1</b></dt> 
<dd>After lock is acquired, before first rsync.</dd> 
<dt><b>HOOK2</b></dt> 
<dd>After first rsync, if successful.</dd> 
<dt><b>HOOK3</b></dt> 
<dd>After second rsync, if successful.</dd> 
<dt><b>HOOK4</b></dt> 
<dd>Right before leaf mirror triggering.</dd>
</dl> <p>Note that Hook3 and Hook4 are likely to be called directly after each other. Difference is: Hook3 is called <i>every</i> time the second rsync was successful, but even if the mirroring needs to re-run thanks to a second push. Hook4 is only effective if we are done with mirroring.</p> <dl> 
<dt><b>HOOK5</b></dt> 
<dd>After leaf mirror trigger, only if we have slave mirrors (<b>HUB=true</b>).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ftpsync</b>(1)</p> <h2>AUTHORS</h2>
<p>Debian mirror team.</p>

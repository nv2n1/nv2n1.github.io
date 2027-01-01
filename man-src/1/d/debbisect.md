---
title: "debbisect(1)"
name: "debbisect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debbisect/"
description: "debbisect – bisect snapshot.debian.org"
---

<p>debbisect – bisect snapshot.debian.org</p> <h2>DESCRIPTION</h2>
<p>usage: debbisect [-h] [-d] [-v] [--cache CACHE] [--nocache] [--port PORT]</p>
<dl> 
 
<dd>[--depends DEPENDS] [--qemu QEMU] [--architecture ARCHITECTURE] [--suite SUITE] [--components COMPONENTS] [--no-find-exact-package] [--ignore-cached-results] good bad script</dd>
</dl>
<p>Execute a script or a shell snippet for a known good timestamp and a known bad timestamp and then bisect the timestamps until a timestamp from snapshot.debian.org is found where the script first fails. Environment variables are used to tell the script which timestamp to test. See ENVIRONMENT VARIABLES below. At the end of the execution, the files debbisect.log.good and debbisect.log.bad are the log files of the last good and last bad run, respectively. By default, a temporary caching proxy is executed to reduce bandwidth usage on snapshot.debian.org. If you plan to run debbisect multiple times on a similar range of timestamps, consider setting a non-temporary cache directory with the <b>--cache</b> option.</p>
<p>The program has three basic modes of operation. In the first, the given script is responsible to set up everything as needed:</p>
<dl> 
 
<dd>$ ./debbisect &quot;last week&quot; today script.sh <br/> $ diff -u debbisect.log.good debbisect.log.bad</dd>
</dl>
<p>If also the <b>--depends</b> option is given, then a chroot of the correct timestamp will be created each time and the script will receive as first argument the path to that chroot. Additionally, this mode allows debbisect to figure out the exact package that was responsible for the failure instead of only presenting you the last good and first bad timestamp.</p>
<p>Lastly, you can also provide the <b>--qemu</b> option. In this mode, your test will be create a qemu virtual machine of the correct timestamp each time. The script will receive the correct ssh config to log into a host named qemu and execute arbitrary commands.</p> <h3>positional arguments:</h3>
<dl> 
<dt>good</dt> 
<dd>good timestamp <b>--</b> see section TIMESTAMPS for valid formats</dd> 
<dt>bad</dt> 
<dd>bad timestamp <b>--</b> see section TIMESTAMPS for valid formats</dd> 
<dt>script</dt> 
<dd>test script <b>--</b> can either be a shell code snippet or an executable script. A non zero exit code indicates failure. When also <b>--depends</b> is used, then the first argument to the script will be the chroot directory. When <b>--qemu</b> is used, then the first argument to the script will an ssh config for a host named qemu.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print lots of debugging statements</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose</dd> 
<dt><b>--cache</b> CACHE</dt> 
<dd>cache directory <b>--</b> by default $TMPDIR is used</dd> 
<dt><b>--nocache</b></dt> 
<dd>disable cache</dd> 
<dt><b>--port</b> PORT</dt> 
<dd>manually choose port number for the apt cache instead of automatically choosing a free port</dd> 
<dt><b>--depends</b> DEPENDS</dt> 
<dd>Comma separated list of binary packages the test script requires. With this option, the test script will run inside a chroot with the requested packages installed.</dd> 
<dt><b>--qemu</b> QEMU</dt> 
<dd>Create qemu virtual machine and pass a ssh config file to the test script. This argument takes a commaseparated series of key=value pairs to specify the virtual machine memory size (via memsize) and the virtual machine disksize (via disksize). Sizes are measured in bytes or with common unit suffixes like M or G. To pick the default values (disksize=4G,memsize=1G) the shorthand 'defaults' can be passed.</dd> 
<dt><b>--architecture</b> ARCHITECTURE</dt> 
<dd>Chosen architecture when creating the chroot with <b>--depends</b> or <b>--qemu</b> (default: native architecture)</dd> 
<dt><b>--suite</b> SUITE</dt> 
<dd>Chosen suite when creating the chroot with <b>--depends</b> or <b>--qemu</b> (default: unstable)</dd> 
<dt><b>--components</b> COMPONENTS</dt> 
<dd>Chosen components (separated by comma or whitespace) when creating the chroot with <b>--depends</b> or <b>--qemu</b> (default: main)</dd> 
<dt><b>--no-find-exact-package</b></dt> 
<dd>Normally, when the <b>--depends</b> argument is given so that debbisect takes care of managing dependencies, the precise package that introduced the problem is determined after bisection by installing the packages that differ between the last good and first bad timestamp one by one. This option disables this feature.</dd> 
<dt><b>--ignore-cached-results</b></dt> 
<dd>Perform a run for a timestamp even if a log file for it exists in the current directory</dd>
</dl> <h2>TIMESTAMPS</h2>
<p>Valid good and bad timestamp formats are either:</p>
<dl> 
 
<dd>&gt; the format used by snapshot.debian.org <br/> &gt; ISO 8601 (with or without time, seconds and timezone) <br/> &gt; RFC 2822 (used in debian/changelog) <br/> &gt; all formats understood by the Python dateutil module (if installed) <br/> &gt; all formats understood by the Python parsedatetime module (if installed)</dd>
</dl>
<p>Without specifying the timezone explicitly, the local offset is used.</p>
<p>Examples (corresponding to the items in above list, respectively):</p>
<dl> 
 
<dd>&gt; 20200313T065326Z <br/> &gt; 2020-03-13T06:53:26+00:00 <br/> &gt; Fri, 29 Nov 2019 14:00:08 +0100 <br/> &gt; 5:50 A.M. on June 13, 1990 <br/> &gt; two weeks ago</dd>
</dl>
<p>The earliest timestamp that works with debbisect should be 2006-08-10.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are available to the test script:</p>
<p>DEBIAN_BISECT_MIRROR Contains the snapshot.d.o mirror address including the</p>
<dl> 
<dt>current timestamp. Can also be generated from</dt> 
<dd>DEBIAN_BISECT_TIMESTAMP as http://snapshot.debian.org/archive/debian/$DEBIAN_BISECT_TIMESTAMP</dd>
</dl>
<p>DEBIAN_BISECT_EPOCH Contains an integer representing the unix epoch of the</p>
<dl> 
<dt>current timestamp. The value of this variable can</dt> 
<dd>directly be assigned to SOURCE_DATE_EPOCH.</dd>
</dl>
<p>DEBIAN_BISECT_TIMESTAMP Contains a timestamp in the format used by</p>
<dl> 
<dt>snapshot.debian.org. Can also be generated from</dt> 
<dd>DEBIAN_BISECT_EPOCH via: date <b>--utc</b> <b>--date=</b>@$DEBIAN_BISECT_EPOCH +%Y%m%dT%H%M%SZ</dd>
</dl>
<p>DEBIAN_BISECT_* All environment variables starting with DEBIAN_BISECT_</p>
<dl> 
 
<dd>are passed to the test script.</dd>
</dl>
<p>http_proxy The address of the apt http caching proxy. Unset the</p>
<dl> 
<dt>variable in your script if you want to disable the</dt> 
<dd>cache.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Just run &quot;do_something&quot; which runs the test and returns a non-zero exit on failure.</p>
<dl> 
 
<dd>$ ./debbisect &quot;last week&quot; today &quot;mmdebstrap --customize-hook='chroot \&quot;\$1\&quot; do_something' unstable - \$DEBIAN_BISECT_MIRROR &gt;/dev/null&quot; <br/> $ diff -u debbisect.log.good debbisect.log.bad</dd>
</dl>
<p>Since the command can easily become very long and quoting very involved, lets instead use a script:</p>
<dl> 
 
<dd>$ cat &lt;&lt; END &gt; script.sh</dd> 
 
<dd>&gt; #!/bin/sh <br/> &gt; set -exu <br/> &gt; mmdebstrap \ <br/> &gt; --verbose \ <br/> &gt; --aptopt='Acquire::Check-Valid-Until &quot;false&quot;' \ <br/> &gt; --variant=apt \ <br/> &gt; --include=pkga,pkgb,pkgc \ <br/> &gt; --customize-hook='chroot &quot;$1&quot; dpkg -l' \ <br/> &gt; --customize-hook='chroot &quot;$1&quot; do_something' \ <br/> &gt; unstable \ <br/> &gt; - \ <br/> &gt; $DEBIAN_BISECT_MIRROR \ <br/> &gt; &gt;/dev/null <br/> &gt; END</dd> 
 
<dd>$ chmod +x script.sh <br/> $ ./debbisect --verbose --cache=./cache &quot;two years ago&quot; yesterday ./script.sh <br/> $ diff -u debbisect.log.good debbisect.log.bad <br/> $ rm -r ./cache</dd>
</dl>
<p>This example sets Acquire::Check-Valid-Until to not fail on snapshot timestamps from &quot;two years ago&quot;, uses the &quot;apt&quot; variant (only Essential:yes plus apt), installs the packages required for the test using --include, runs &quot;dpkg -l&quot; so that we can see which packages differed in the logs at the end and uses --cache=cache so that the apt cache does not get discarded at the end and the command can be re-run without downloading everything from snapshot.debian.org again.</p>
<p>If you want to build a source package you can use the script shipped by devscripts as /usr/share/doc/devscripts/examples/debbisect_buildsrc.sh and either use it unmodified like this:</p>
<dl> 
 
<dd>$ DEBIAN_BISECT_SRCPKG=mysrc ./debbisect &quot;two years ago&quot; yesterday /usr/share/doc/devscripts/examples/debbisect_buildsrc.sh</dd>
</dl>
<p>or use the script as a starting point to do your own custom builds.</p>
<p>Once debbisect has finished bisecting and figured out the last good and the first bad timestamp, there might be more than one package that differs in version between these two timestamps. debbisect can figure out which package is the culprit if you hand it control over installing dependencies for you via the --depends option. With that option active, the script will not be responsible to set up a chroot itself but is given the path to an existing chroot as the first argument. Here is a real example that verifies the package responsible for Debian bug #912935:</p>
<dl> 
 
<dd>$ ./debbisect --depends=botch &quot;2018-11-17&quot; &quot;2018-11-22&quot; 'chroot &quot;$1&quot; botch-dose2html --packages=/dev/null --help'</dd> 
 
<dd>[...] test upgrading python3-minimal 3.6.7-1 -&gt; 3.7.1-2...</dd> 
 
<dd>upgrading python3-minimal triggered the problem</dd>
</dl>
<p>If you want to run above test under qemu, then you would run:</p>
<dl> 
 
<dd>$ ./debbisect --depends=botch --qemu=defaults &quot;2018-11-17&quot; &quot;2018-11-22&quot; 'ssh -F &quot;$1&quot; qemu botch-dose2html --packages=/dev/null --help'</dd>
</dl>
<p>In the last two examples we omitted the --cache argument for brevity. But please make use of it to reduce the load on snapshot.debian.org.</p> <h2>AUTHOR</h2>
<p>Written by Johannes Schauer Marin Rodrigues &lt;josch@debian.org&gt;</p>

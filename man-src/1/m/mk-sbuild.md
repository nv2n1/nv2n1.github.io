---
title: "mk-sbuild(1)"
name: "mk-sbuild"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mk-sbuild/"
description: "mk-sbuild – creates chroots via schroot and sbuild"
---

<p>mk-sbuild – creates chroots via schroot and sbuild</p>
 <h2>SYNOPSIS</h2>
<pre><code>mk-sbuild [options...] &lt;release&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>mk-sbuild</b> creates chroots via schroot and sbuild.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the command line options for mk-sbuild:</p>
<dl> 
<dt><b>--arch=<i>ARCH</i></b></dt> 
<dd>What architecture to select (defaults to the native architecture).</dd> 
<dt><b>--target=ARCH</b></dt> 
<dd>Set up the chroot as a cross-building environment targeting the specified architecture.</dd> 
<dt><b>--name=<i>NAME</i></b></dt> 
<dd>Base name for the schroot (arch is appended).</dd> 
<dt><b>--personality=<i>PERSONALITY</i></b></dt> 
<dd>What personality to use (defaults to match <b>--arch</b>).</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn on script debugging.</dd> 
<dt><b>--skip-updates</b></dt> 
<dd>Do not include the <b>-updates</b> pocket in the installed <b>sources.list</b>.</dd> 
<dt><b>--skip-proposed</b></dt> 
<dd>Do not include the <b>-proposed</b> pocket in the installed <b>sources.list</b>.</dd> 
<dt><b>--source-template=<i>FILE</i></b></dt> 
<dd>Use <i>FILE</i> as the <b>sources.list</b> template (defaults to <i>$HOME</i><b>/.mk-sbuild.sources</b>).</dd> 
<dt><b>--debootstrap-mirror=<i>URL</i></b></dt> 
<dd>Use <i>URL</i> as the debootstrap source (defaults to <b>http://ports.ubuntu.com</b> where appropriate, official Ubuntu repositories for the supported architectures).</dd> 
<dt><b>--debootstrap-include=<i>alpha,beta</i></b></dt> 
<dd>Pass along a comma separated list of packages to debootstrap's <b>--include</b> argument. See <b>debootstrap</b> (8) for more details.</dd> 
<dt><b>--debootstrap-exclude=<i>alpha,beta</i></b></dt> 
<dd>Pass along a comma separated list of packages to debootstrap's <b>--exclude</b> argument. <b>WARNING:</b> be careful using this option as you can end up excluding essential package. See <b>debootstrap </b>(8) for more details.</dd> 
<dt><b>--debootstrap-keyring=<i>keyring</i></b></dt> 
<dd>Pass along the path to a gpg keyring file to debootsrap's <b>--keyring</b> argument. See <b>debootstrap</b> (8) for more details.</dd> 
<dt><b>--debootstrap-no-check-gpg</b></dt> 
<dd>Disable checking gpg signatures of downloaded Release files by using debootstrap's <b>--no-check-gpg</b> option. See <b>debootstrap</b> (8) for more details.</dd> 
<dt><b>--debootstrap-proxy=<i>PROXY</i></b></dt> 
<dd>Use <i>PROXY</i> as apt proxy.</dd> 
<dt><b>--eatmydata</b></dt> 
<dd>Install and use eatmydata (default)</dd> 
<dt><b>--skip-eatmydata</b></dt> 
<dd>Don't install and use eatmydata</dd> 
<dt><b>--distro=<i>DISTRO</i></b></dt> 
<dd>Enable distro-specific logic. When not provided, the distribution is determined from <i>release</i>. Currently known distros: &quot;<b>debian</b>&quot; and &quot;<b>ubuntu</b>&quot;.</dd> 
<dt><b>--vg=<i>VOLUME_GROUP</i></b></dt> 
<dd>Specify a volume group, and subsequently use a default <b>SCHROOT_TYPE</b> of &quot;<b>lvm-snapshot</b>&quot; rather than &quot;<b>directory</b>&quot; (via overlayfs or aufs) mounts.</dd> 
<dt><b>--zfs-dataset=<i>DATASET</i></b></dt> 
<dd>Specify a zfs dataset, and subsequently use a default <b>SCHROOT_TYPE</b> of &quot;<b>zfs-snapshot</b>&quot; rather than &quot;<b>directory</b>&quot; (via overlayfs or aufs) mounts.</dd> 
<dt><b>--type=<i>SHROOT_TYPE</i></b></dt> 
<dd>Specify a <b>SCHROOT_TYPE</b>. Supported values are &quot;<b>directory</b>&quot; (default if <b>--vg</b> not specified), &quot;<b>lvm-snapshot</b>&quot; (default if <b>--vg</b> specified), &quot;<b>btrfs-snapshot</b>&quot;, &quot;<b>zfs-snapshot</b>&quot; and &quot;<b>file</b>&quot;.</dd> 
<dt><b>--ccache</b></dt> 
<dd>Enable usage of <b>ccache</b> by default. See <b>ccache</b> (1) for more details.</dd> 
<dt><b>--ccache-dir=<i>PATH</i></b></dt> 
<dd>Use <b>PATH</b> as schroot ccache directory. This directory can be safely shared by multiple schroots, but they will all use the same <b>CCACHE_MAXSIZE</b>. Defaults to /var/cache/ccache-sbuild. See <b>ccache</b> (1) for more details.</dd> 
<dt><b>--ccache-size=<i>SIZE</i></b></dt> 
<dd>Sets <b>SIZE</b> as the schroot <b>CCACHE_DIR</b> max-size used by ccache. See <b>ccache</b> (1) for more details.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>LV_SIZE</b></dt> 
<dd>Size of source LVs (defaults to 5G).</dd> 
<dt><b>SNAPSHOT_SIZE</b></dt> 
<dd>Size of snapshot LVs (defaults to 4G).</dd> 
<dt><b>SCHROOT_CONF_SUFFIX</b></dt> 
<dd>Lines to append to schroot entries.</dd> 
<dt><b>SCHROOT_PROFILE</b></dt> 
<dd>Profile to use with schroot. (defaults to sbuild)</dd> 
<dt><b>SKIP_UPDATES</b></dt> 
<dd>Do not include the <b>-updates</b> pocket (same as <b>--skip-updates</b>)</dd> 
<dt><b>SKIP_PROPOSED</b></dt> 
<dd>Do not include the <b>-proposed</b> pocket (same as <b>--skip-proposed</b>)</dd> 
<dt><b>DEBOOTSTRAP_MIRROR</b></dt> 
<dd>Mirror location (same as <b>--debootstrap-mirror</b>)</dd> 
<dt><b>DEBOOTSTRAP_INCLUDE</b></dt> 
<dd>Comma separated list of packages to include when bootstrapping (same as <b>--debootstrap-include</b>)</dd> 
<dt><b>DEBOOTSTRAP_EXCLUDE</b></dt> 
<dd>Comma separated list of packages to exclude when bootstrapping (same as <b>--debootstrap-exclude</b>; see warning above)</dd> 
<dt><b>DEBOOTSTRAP_KEYRING</b></dt> 
<dd>Keyring file to use for checking gpg signatures of retrieved release files (same as <b>--debootstrap-keyring</b>)</dd> 
<dt><b>DEBOOTSTRAP_NO_CHECK_GPG</b></dt> 
<dd>Disable gpg verification of retrieved release files (same as <b>--debootstrap-no-check-gpg</b>)</dd> 
<dt><b>DEBOOTSTRAP_PROXY</b></dt> 
<dd>Proxy to use for apt. (same as <b>--debootstrap-proxy</b>)</dd> 
<dt><b>EATMYDATA</b></dt> 
<dd>Enable or disable eatmydata usage, see <b>--eatmydata</b> and <b>--skip-eatmydata</b></dd> 
<dt><b>SOURCE_CHROOTS_DIR</b></dt> 
<dd>Use <b>SOURCE_CHROOTS_DIR</b> as home of schroot source directories. (default <b>/var/lib/schroot/chroots</b>)</dd> 
<dt><b>SOURCE_CHROOTS_TGZ</b></dt> 
<dd>Use <b>SOURCE_CHROOTS_TGZ</b> as home of schroot source tarballs. (default <b>/var/lib/schroot/tarballs</b>)</dd> 
<dt><b>CHROOT_SNAPSHOT_DIR</b></dt> 
<dd>Use <b>CHROOT_SNAPSHOT_DIR</b> as home of mounted btrfs snapshots. (default <b>/var/lib/schroot/snapshots</b>)</dd> 
<dt><b>CCACHE</b></dt> 
<dd>Enable <b>ccache</b> (1) by default. (defaults to <b>0</b>)</dd> 
<dt><b>CCACHE_DIR</b></dt> 
<dd>Use <b>CCACHE_DIR</b> as the <b>ccache</b> (1) directory. (default <b>/var/cache/ccache-sbuild</b>)</dd> 
<dt><b>CCACHE_SIZE</b></dt> 
<dd>Use <b>CCACHE_SIZE</b> as the <b>ccache</b> (1) max-size. (defaults to <b>4G</b>)   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME</i><b>/.mk-sbuild.rc</b></dt> 
<dd>Sourced for environment variables (defined above).</dd> 
<dt><i>$HOME</i><b>/.mk-sbuild.sources[<b>.</b></b><i><b>$DISTRO</b>]</i></dt> 
<dd>Can contain a customized <b>sources.list</b>. It will be read when creating the schroot. If a file with &quot;<b>.ubuntu</b>&quot; or &quot;<b>.debian</b>&quot; is found (as appropriate) it will use used instead. See <b>sources.list</b> (5) for more details on the format.</dd> 
<dt><i>$HOME</i><b>/.mk-sbuild.schroot.conf[<b>.</b></b><i><b>$SCHROOT_TYPE</b>]</i></dt> 
<dd>Can contain a customized configuration section to be inserted into <b>/etc/schroot/schroot.conf</b>. If a file with &quot;<b>.lvm-snapshot</b>&quot;, &quot;<b>.directory</b>&quot;, &quot;<b>.file</b>&quot;, or &quot;<b>btrfs-snapshot</b>&quot; is found (as appropriate) that file will use used instead. See <b>schroot.conf</b> (5) for more details on the format.</dd>
</dl> <h2>USING THE CHROOTS</h2>
<dl> 
<dt>To CHANGE the golden image: <b>sudo schroot -c </b><i>${SCHROOT_NAME}</i><b>-source -u root</b></dt> 
 
<dt>To ENTER an image snapshot: <b>schroot -c </b><i>$SCHROOT_NAME</i></dt> 
 
<dt>To BUILD within a snapshot: <b>sbuild -A -d </b><i>$SCHROOT_NAME $PACKAGE</i><b>*.dsc</b></dt> 
 
<dt>for example, to update the packages in a <b>sid-amd64</b> golden image:</dt> 
<dd><b>schroot -c sid-amd64-source -u root -- sh -c &quot;apt-get -qq update &amp;&amp; apt-get -qy upgrade &amp;&amp; apt-get clean&quot; &lt;/dev/null</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sbuild-setup</b>(7), <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5), <b>schroot.conf</b>(5), <b>https://help.ubuntu.com/community/SbuildLVMHowto</b></p>
 <h2>AUTHOR</h2>
<p><b>mk-sbuild</b> was written by Kees Cook &lt;kees@ubuntu.com&gt;. This man page was written by Ryan Kavanagh &lt;ryanakca@kubuntu.org&gt;. Both are released under the GNU General Public License, version 3 or later.</p>

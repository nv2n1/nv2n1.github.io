---
title: "persistence.conf(5)"
name: "persistence-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-persistence-conf/"
description: "persistence.conf – Configuration file for persistence media in live-boot"
---

<p><b>persistence.conf</b> - Configuration file for persistence media in live-boot</p>
 <h2>DESCRIPTION</h2>
<p>If live-boot probes a persistence volume with the label (or GPT name, or file name, but from now on we will just say &quot;label&quot;) &quot;persistence&quot;, that volume's persistence is fully customizable through the <b>persistence.conf</b> file stored on the root of its file system. Any such labeled volume must have such a file, or it will be ignored.</p>
<p>The format of <b>persistence.conf</b> allows empty lines and lines starting with a &quot;#&quot; (used for comments), both which will be ignored. A so called &quot;custom mount&quot; has the format:</p>

<p><i>DIR</i> [<i>OPTION</i>]...</p>
<p>which roughly translates to &quot;make <i>DIR</i> persistence in the way described by the list of <i>OPTION</i>s&quot;.</p>
<p>For each custom mount <i>DIR</i> must be an absolute path that cannot contain white spaces or the special . and .. path components, and cannot be /live (or any of its sub-directories). Once activated all changes (file deletion, creation and modification) to <i>DIR</i> on the live file system are stored persistently into a path equivalent to <i>DIR</i> on the persistence media, called the source directory. The default way to achieve persistence is to simply bind-mount the corresponding source directory to <i>DIR</i>, but this can be changed through the use of <i>OPTION</i>s.</p>
<p>All custom mounts will be done in an order so that no two custom mounts can &quot;hide&quot; each other. For instance, if we have the two <i>DIR</i>:s /a and /a/b it would always be the case that /a is mounted first, then /a/b. This remains true no matter how the lines in <b>persistence.conf</b> are ordered, or if several <b>persistence.conf</b> files on different persistence media are used at the same time. However, it is forbidden for custom mounts to have their source directory inside the source directory of another custom mount, so the source directories that are auto-created by live-boot does not support &quot;nested&quot; mounts like /a and /a/b on the same media. In this case you must use the <b>source</b> option (see below) to make sure that they are stored in different source directories.</p>
<p>When a source directory doesn't exist on the persistence media for a certain custom mount, it will be created automatically, and permissions and ownership will be optimistically set according to <i>DIR</i>. It will also be bootstrapped by copying the contents of the <i>DIR</i> into its source directory on the persistence media. The bootstrapping will not happen when the <b>link</b> or <b>union</b> options are used (see below).</p>
 <h2>OPTIONS</h2>
<p>Custom mounts defined in <b>persistence.conf</b> accept the following options in a comma-separated list:</p>
<dl> 
<dt><b>source</b>=<i>PATH</i></dt> 
<dd>When given, store the persistence changes into <i>PATH</i> on the persistence media. <i>PATH</i> must be a relative path (with respect to the persistence media root) that cannot contain white spaces or the special . or .. path components, with the exception that it can be just . which means the persistence media root. This option is mostly relevant if you want to nest custom mounts, which otherwise would cause errors, or if you want to make the whole media root available (similar to the now deprecated <b>home-rw</b> type of persistence).</dd>
</dl>
<p>The following options are mutually exclusive (only the last given one will be in effect):</p>
<dl> 
<dt><b>bind</b></dt> 
<dd>Bind-mount the source directory to <i>DIR</i>. This is the default.</dd> 
<dt><b>link</b></dt> 
<dd>Create the directory structure of the source directory on the persistence media in <i>DIR</i> and create symbolic links from the corresponding place in <i>DIR</i> to each file in the source directory. Existing files or directories with the same name as any link will be overwritten. Note that deleting the links in <i>DIR</i> will only remove the link, not the corresponding file in the source; removed links will reappear after a reboot. To permanently add or delete a file one must do so directly in the source directory.</dd> 
 
<dd>Effectively <b>link</b> will make only files already in the source directory persistent, not any other files in <i>DIR</i>. These files must be manually added to the source directory to make use of this option, and they will appear in <i>DIR</i> in addition to files already there. This option is useful when only certain files need to be persistent, not the whole directory they're in, e.g. some configuration files in a user's home directory.</dd> 
<dt><b>union</b></dt> 
<dd>Save the rw branch of a union on the persistence media, so only the changes are stored persistently. This can potentially reduce disk usage compared to bind-mounts, and will not hide files added to the read-only media. One caveat is that the union will use <i>DIR</i> from the image's read-only file system, not the real file system root, so files created after boot (e.g. by live-config) will not appear in the union. This option will use the union file system specified by live-boot's <b>union</b> boot parameter.  </dd>
</dl> <h2>DIRECTORIES</h2>
<dl> 
<dt><b>/live/persistence</b></dt> 
<dd>All persistence volumes will be mounted here (in a directory corresponding to the device name). The <b>persistence.conf</b> file can easily be edited through this mount, as well as any source directories (which is especially practical for custom mounts using the <b>link</b> option).  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Let's say we have a persistence volume <i>VOL</i> with the a <b>persistence.conf</b> file containing the following four lines (numbered for ease of reference):</p>
<dl> 
<dt>1.</dt> 
<dd>/home/user1 link,source=config-files/user1</dd> 
<dt>2.</dt> 
<dd>/home/user2 link,source=config-files/user2</dd> 
<dt>3.</dt> 
<dd>/home</dd> 
<dt>4.</dt> 
<dd>/usr union</dd>
</dl>
<p>The corresponding source directories are:</p>
<dl> 
<dt>1.</dt> 
<dd><i>VOL</i>/config-files/user1 (but it would be <i>VOL</i>/home/user1 without the <b>source</b> option)</dd> 
<dt>2.</dt> 
<dd><i>VOL</i>/config-files/user2 (but it would be <i>VOL</i>/home/user2 without the <b>source</b> option)</dd> 
<dt>3.</dt> 
<dd><i>VOL</i>/home</dd> 
<dt>4.</dt> 
<dd><i>VOL</i>/usr</dd>
</dl>
<p>It was necessary to set the <b>source</b> options for 1 and 2, since they otherwise would become nested with 3's source, which is invalid.</p>
<p>Line 3 will be taken care of before line 1 and 2 in order to prevent custom mounts 1 and 2 from being hidden by 3. When line 3 is handled, <i>VOL</i>/home is simply bind-mounted on /home. To illustrate what happens for lines 1 and 2, let's say that the following files exist:</p>
<dl> 
<dt>a.</dt> 
<dd><i>VOL</i>/config-files/user1/.emacs</dd> 
<dt>b.</dt> 
<dd><i>VOL</i>/config-files/user2/.bashrc</dd> 
<dt>c.</dt> 
<dd><i>VOL</i>/config-files/user2/.ssh/config</dd>
</dl>
<p>Then the following links and directories will be created:</p>
<dl> 
<dt>Link:</dt> 
<dd>/home/user1/.emacs -&gt; <i>VOL</i>/config-files/user1/.emacs (from a)</dd> 
<dt>Link:</dt> 
<dd>/home/user2/.bashrc -&gt; <i>VOL</i>/config-files/user2/.bashrc (from b)</dd> 
<dt>Dir:</dt> 
<dd>/home/user2/.ssh (from c)</dd> 
<dt>Link:</dt> 
<dd>/home/user2/.ssh/config -&gt; <i>VOL</i>/config-files/user2/.ssh/config (from c)</dd>
</dl>
<p>One could argue, though, that lines 1 and 2 in the example <b>persistence.conf</b> file above are unnecessary since line 3 already would make all of /home persistent. The <b>link</b> option is intended for situations where you don't want a complete directory to be persistent, only certain files in it or its sub-directories.</p>
<p>Line 4 can be mounted at any time since its <i>DIR</i> (and source directory) is completely disjoint from all the other custom mounts. When mounted, <i>VOL</i>/usr will be the rw branch due to the <b>union</b> option, and will only contain the difference compared to the underlying read-only file system. Hence packages could be installed into /usr with great space-wise efficiency compared to bind-mounts, since in the latter case all of /usr would have to be copied into <i>VOL</i>/usr during the initial bootstrap.</p>
 <h2>SEE ALSO</h2>
<p><i>live-boot</i>(7)</p>
<p><i>live-build</i>(7)</p>
<p><i>live-config</i>(7)</p>
<p><i>live-tools</i>(7)</p>
 <h2>HOMEPAGE</h2>
<p>More information about live-boot and the Debian Live project can be found on the homepage at &lt;<i>https://wiki.debian.org/DebianLive</i>&gt; and in the manual at &lt;<i>https://live-team.pages.debian.net/live-manual/</i>&gt;.</p>
 <h2>BUGS</h2>
<p>Bugs can be reported by submitting a bugreport for the live-boot package in the Bug Tracking System at &lt;<i>http://bugs.debian.org/</i>&gt; or by writing a mail to the Debian Live mailing list at &lt;<i>debian-live@lists.debian.org</i>&gt;.</p>
 <h2>AUTHOR</h2>
<p>live-boot was originally written by Daniel Baumann &lt;<i>mail@daniel-baumann.ch</i>&gt;. Since 2016 development has been continued by the Debian Live team.</p>

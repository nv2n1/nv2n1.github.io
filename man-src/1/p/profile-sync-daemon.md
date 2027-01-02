---
title: "profile-sync-daemon(1)"
name: "profile-sync-daemon"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profile-sync-daemon/"
description: "Profile-sync-daemon – Symlinks and syncs browser profiles to RAM (tmpfs) thus reducing HDD/SSD calls and speeding up browsers."
---

<p><b>Profile-sync-daemon </b>- Symlinks and syncs browser profiles to RAM (tmpfs) thus reducing HDD/SSD calls and speeding up browsers. <b></b></p> <h2>DESCRIPTION</h2>
<p>Profile-sync-daemon (psd) is a tiny pseudo-daemon designed to manage browser profile/profiles in tmpfs and to periodically sync back to the physical disk (HDD/SSD). This is accomplished by an innovative use of rsync to maintain synchronization between a tmpfs copy and media-bound backup of the browser profile/profiles. Additionally, psd features several crash-recovery features.</p>
<p>Design goals of psd:</p> <ul> <li>Completely transparent user experience.</li> <li>Speed.</li>
</ul> <p>Since the profile/profiles, browser cache*, etc. are relocated into tmpfs (RAM disk), the corresponding I/O associated with using the browser is also redirected from the physical disk to the RAM, thus improving browser responsiveness during read/writes to profiles.</p>
<p>*Note that some browsers such as Chrome/Chromium, Firefox, Midori, and Rekonq actually keep their cache directories separate from their browser profile directory. It is not within the scope of Profile-sync-daemon to modify this behavior; users wishing to relocate this directory, may refer to the following url for several work-arounds: https://wiki.archlinux.org/index.php/Chromium_Tips_and_Tweaks#Cache_in_tmpfs</p> <h2>SETUP</h2>
<p>$XDG_CONFIG_HOME/psd/psd.conf (referred to hereafter as &quot;the config file&quot;) contains all user managed settings.</p>
<p>NOTE: edits made to the config file while psd is active will be applied only after the service has been restarted.</p> <ul> <li>With the release of v7.00 of psd overlayfs mode is the only supported option. It improve sync speed and offers a smaller memory footprint.</li> <li>Optionally define which browsers are to be managed in the BROWSERS array. If none are defined, the default is all detected browsers.</li> <li>Optionally disable the use of crash-recovery snapshots (not recommended). Do this in the USE_BACKUPS variable.</li> <li>Optionally define the number of crash-recovery snapshots to keep. Do this in the BACKUP_LIMIT variable.</li>
</ul> <p>NOTE: occasionally, updates/changes are made to the default config file (/usr/share/psd/psd.conf) upstream. The user copy ($XDG_CONFIG_HOME/psd/psd.conf) will need to be diffed against it.</p> <h2>RUNNING PSD</h2> <h3>PREVIEW MODE</h3>
<p>The preview option can be called to show users exactly what psd will do/is doing based on the entries in the config file. It will also provide useful information such as profile size, paths, and if any recovery snapshots have been created.</p>
<p>% Profile-sync-daemon v7.00</p>

<pre> systemd service: active
 resync-timer:    active
 Psd will manage the following per /home/facade/.config/psd/.psd.conf:
 browser/psname:  chromium/chromium
 owner/group id:  facade/100
 sync target:     /home/facade/.config/chromium
 tmpfs dir:       /run/user/1000/psd/facade-chromium
 profile size:    110M
 overlayfs size:  64M
 recovery dirs:   none
 browser/psname:  firefox/firefox
 owner/group id:  facade/100
 sync target:     /home/facade/.config/mozilla/firefox/z0pauair.default
 tmpfs dir:       /run/user/1000/psd/facade-firefox-z0pauair.default
 profile size:    4.0K
 overlayfs size:  0
 recovery dirs:   none
 browser/psname:  firefox/firefox
 owner/group id:  facade/100
 sync target:     /home/facade/.config/mozilla/firefox/kgtk05jp.default-release
 tmpfs dir:       /run/user/1000/psd/facade-firefox-kgtk05jp.default-release
 profile size:    20M
 overlayfs size:  19M
 recovery dirs:   none
</pre> <h3>START AND STOP PSD</h3>
<p>Psd ships with a systemd user service to start or stop it (psd.service).</p>
<p>Additionally, a provided resync-timer will run an hourly resync from tmpfs back to the disk. The resync-timer is started automatically with psd.service so there is no need to start the timer; only start psd.service.</p>
<p>Of course, the frequency of the resync can be adjusted with a systemd drop-in. For example, to trigger the resync every 15 minutes:</p>

<pre> % systemctl --user edit psd-resync.timer
 [Timer]
 OnCalendar=*:0/15
 % systemctl --user [option] psd.service
</pre> <h3>CLEAN MODE</h3>
<p>The clean mode will delete ALL recovery snapshots that have accumulated. Only run it when sure these are no longer needed.</p>

<pre> % psd c
 Profile-sync-daemon v7.00
 Deleting 2 crashrecovery dirs for profile /home/facade/.config/chromium
  /home/facade/.config/chromium-backup-crashrecovery-20260209_171359
  /home/facade/.config/chromium-backup-crashrecovery-20260209_112204
</pre> <h2>SUPPORTED BROWSERS</h2>
<ul> <li>Chromium (stable, beta, and dev)</li> <li>Conkeror</li> <li>Epiphany</li> <li>Falkon</li> <li>Firefox (version 147 and above use freedesktop.org XDG base dir specs others use legacy ~/.mozilla)</li> <li>Firefox-trunk (this is an Ubuntu-only browser: http://www.webupd8.org/2011/05/install-firefox-nightly-from-ubuntu-ppa.html)</li> <li>Google Chrome (stable, beta, and dev)</li> <li>Heftig's version of Aurora (Arch Linux: https://bbs.archlinux.org/viewtopic.php?id=117157)</li> <li>Icecat</li> <li>Iceweasel</li> <li>Inox (https://bbs.archlinux.org/viewtopic.php?id=198763)</li> <li>Luakit</li> <li>Midori</li> <li>Opera (legacy, stable, next, and developer)</li> <li>Otter-browser</li> <li>Palemoon</li> <li>QupZilla</li> <li>Qutebrowser</li> <li>Rekonq</li> <li>Seamonkey</li> <li>Vivaldi</li> <li>Vivaldi-snapshot</li>
</ul><p>Psd's infrastructure can work in principal with any browser that uses a generic chrome or mozilla, etc. format. User supplied profiles are provided in /usr/share/psd/contrib/ and can be manually copied to /usr/share/psd/browsers/ if one wishes to sync that particular browser. Make a corresponding entry in the BROWSERS array within the config file. Support for these is unsupported.</p> <h2>NOTE ON SYMLINKED PROFILES</h2>
<p>Currently, psd does not support symlinked profiles and will refuse to sync if one is detected. For example, your firefox profile is ~/.mozilla/firefox/f8cv8bfu.default but you have moved that directory to /foo/bar/f8cv8bfu.default and replaced it with symlink:</p>

<pre> % ls -l ~/.mozilla/firefox
 lrwxrwxrwx 1 facade users  26 Oct  1 17:02 f8cv8bfu.default -&gt; /foo/bar/f8cv8bfu.default
</pre><p>Running psd in preview mode will end in an error informing you of this:</p>
<pre> % psd p
 Warning!
 /home/facade/.mozilla/firefox/f8cv8bfu.default appears to be a symlink but these are not supported.
 Please make the browser profile a live directory and try again. Exiting.
</pre><p>A proper work around for firefox is to simply edit ~/.mozilla/firefox/profiles.ini defining the canonical path there. One also needs to adjust the IsRelative flag like so:</p>
<pre> [Profile0]
 Name=default
 IsRelative=0
 Path=/foo/bar/f8cv8bfu.default
</pre><p>Other solutions may exist for other browsers but documenting them all here is out of scope.</p><h2>SUPPORTED DISTROS</h2>
<p>Since psd is just a bash script with a systemd service, it should run on any flavor of Linux running systemd. Several distros provide an official package or user-maintained option to install psd. One can also build psd from source. See the official website for available packages, dependencies, and installation instructions</p> <h2>FAQ</h2>
<p>Q1: Why do I have another browser profile directory &quot;foo-back-ovfs&quot; when I enable overlayfs?</p>
<p>A1: The way overlayfs works is to mount a read-only base copy (so-called lower dir) of the profile, and manage the new data on top of that. In order to avoid resyncing to the read-only filesystem, a copy is used instead. So using overlayfs is a trade-off: faster initial sync times and less memory usage vs. disk space in the home dir.</p>
<p>Q2: I need more memory to accommodate my profile/profiles in /run/user/xxxx. How can I allocate more?</p>
<p>A2: The standard way of controlling the size of /run/user/ is the RuntimeDirectorySize directive in logind.conf (see the man page for logind.conf for more). By default, 10% of physical memory is used but one can increase it safely. Remember that tmpfs only consumes what is actually used; the number specified here is just a maximum allowed.</p>
<p>Q3: My system crashed for some reason and psd didn't sync back. What do I do?</p>
<p>A3: The &quot;last good&quot; backup of the browser profile/profiles should be the filesystem. Upon restarting psd (on a reboot for example), a check is performed to see if the symlink to the tmpfs copy of the profile is invalid. If it is invalid, psd will snapshot the &quot;last good&quot; backup before it rotates it back into place. This is more for a sanity check that psd did no harm and that any data loss was a function of something else.</p>
<p>Q4: Where can I find this snapshot?</p>
<p>A4: It depends on the browser. The snapshot will be located in the same directory as the browser profile and it will contain a date-time-stamp that corresponds to the time at which the recovery took place. For example, a chromium snapshot will be ~/.config/chromium-backup-crashrecovery-20130912_153310 -- of course, the date_time suffix will be different.</p>
<p>Q5: How can I restore the snapshot?</p>
<p>A5: Follow these steps:</p> <dl> 
<dt>1.</dt> 
<dd>Stop psd.</dd> 
<dt>2.</dt> 
<dd>Move the &quot;bad&quot; copy of the profile to a backup (don't blindly delete anything).</dd> 
<dt>3.</dt> 
<dd>Copy the snapshot directory to the name that browser expects.</dd>
</dl>
<p>Example using chromium:</p>
<dl> 
<dt>1.</dt> 
<dd>systemctl <b>--user</b> stop psd.service</dd> 
<dt>2.</dt> 
<dd>mv ~/.config/chromium ~/.config/chromium-bad</dd> 
<dt>3.</dt> 
<dd>cp <b>-a</b> ~/.config/chromium-backup-crashrecovery-20130912_153310 ~/.config/chromium</dd>
</dl> <p>At this point, launch chromium which will use the backup snapshot just copied into place. If all is well, it is safe to delete ~/.config/chromium-bad and the snapshot. Remember, to start psd, no browsers must be open (or psd will refuse to start).</p>
<p>Q6: Can psd delete the snapshots automatically?</p>
<p>A6: Yes, run psd with the &quot;clean&quot; switch to delete snapshots.</p> <h2>CONTRIBUTE</h2>
<p>Users wishing to contribute to this project, should fork it and send a pull request. Source is freely available on github.</p> <h2>BUGS</h2>
<p>Discovered a bug? Please open an issue.</p> <dl> 
<dt>•</dt> 
<dd>Several cases of data loss have been reported when using eCryptFS and psd, therefore until this issue is flushed out, users of eCryptFS are encouraged not to use psd unless willing to help troubleshoot suspected browser corruption. See: https://github.com/graysky2/profile-sync-daemon/issues/158</dd>
</dl> <h2>ONLINE</h2>
<ul> <li>Project page: https://github.com/graysky2/profile-sync-daemon</li> <li>Wiki page: https://wiki.archlinux.org/index.php/Profile-sync-daemon</li>
</ul> <h2>AUTHOR</h2>
<p>graysky (therealgraysky AT proton DOT me)</p>

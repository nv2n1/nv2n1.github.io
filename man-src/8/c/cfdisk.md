---
title: "cfdisk(8)"
name: "cfdisk"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cfdisk/"
description: "cfdisk – display or manipulate a disk partition table"
---

<p>cfdisk – display or manipulate a disk partition table</p> <h2>SYNOPSIS</h2>
<pre><code>cfdisk [options] [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>cfdisk</b> is a curses-based program for partitioning any block device. The default device is <i>/dev/sda</i>.</p>
<p>Note that <b>cfdisk</b> provides basic partitioning functionality with a user-friendly interface. If you need advanced features, use <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8) instead.</p>
<p>All disk label changes will remain in memory only, and the disk will be unmodified until you decide to write your changes. Be careful before using the write command.</p>
<p>Since version 2.25 <b>cfdisk</b> supports MBR (DOS), GPT, SUN and SGI disk labels, but no longer provides any functionality for CHS (Cylinder-Head-Sector) addressing. CHS has never been important for Linux, and this addressing concept does not make any sense for new devices.</p>
<p>Since version 2.25 <b>cfdisk</b> also does not provide a 'print' command any more. This functionality is provided by the utilities <b><a href="/docs/linux/man/8-partx/">partx</a></b>(8) and <b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8) in a very comfortable and rich way.</p>
<p>If you want to remove an old partition table from a device, use <b><a href="/docs/linux/man/8-wipefs/">wipefs</a></b>(8).</p> <h2>OPTIONS</h2>
<p><b>-L</b>, <b>--color</b>[<b>=</b><i>when</i>]</p>
<p>Colorize the output. The optional argument <i>when</i> can be <b>auto</b>, <b>never</b> or <b>always</b>. If the <i>when</i> argument is omitted, it defaults to <b>auto</b>. The colors can be disabled, for the current built-in default see <b>--help</b> output. See also the <b>COLORS</b> section.</p>
<p><b>--lock</b>[<b>=</b><i>mode</i>]</p>
<p>Use an exclusive BSD lock for the device or file that is operated upon. The optional argument <i>mode</i> can be <b>yes</b> (<b>1</b>), <b>no</b> (<b>0</b>), or <b>nonblock</b>. If the <i>mode</i> argument is omitted, it defaults to <b>yes</b>. This option overrides the environment variable <b>$LOCK_BLOCK_DEVICE</b>. The default is to not use any lock at all, but using a lock is recommended to avoid collisions with <b><a href="/docs/linux/man/8-systemd-udevd/">systemd-udevd</a></b>(8) or other tools.</p>
<p><b>-r</b>, <b>--read-only</b></p>
<p>Forced open in read-only mode.</p>
<p><b>-b</b>, <b>--sector-size</b> <i>sectorsize</i></p>
<p>Specify the sector size of the disk. Valid values are 512, 1024, 2048, and 4096. The kernel is aware of the sector size for regular block devices. Use this option only on very old kernels, when working with disk images, or to override the kernel’s default sector size. Since util-linux-2.17, <b>fdisk</b> distinguishes between logical and physical sector size. This option changes both sector sizes to the specified <i>sectorsize</i>.</p>
<p><b>-z</b>, <b>--zero</b></p>
<p>Start with an in-memory zeroed partition table. This option does not zero the partition table on the disk; rather, it simply starts the program without reading the existing partition table. This option allows you to create a new partition table from scratch or from an <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8)-compatible script.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>COMMANDS</h2>
<p>The commands for <b>cfdisk</b> can be entered by pressing the corresponding key (pressing <i>Enter</i> after the command is not necessary). Here is a list of the available commands:</p>
<p><b>b</b></p>
<p>Toggle the bootable flag of the current partition. This allows you to select which primary partition is bootable on the drive. This command may not be available for all partition label types.</p>
<p><b>d</b></p>
<p>Delete the current partition. This will convert the current partition into free space and merge it with any free space immediately surrounding the current partition. A partition already marked as free space or marked as unusable cannot be deleted.</p>
<p><b>h</b></p>
<p>Show the help screen.</p>
<p><b>n</b></p>
<p>Create a new partition from free space. <b>cfdisk</b> then prompts you for the size of the partition you want to create. The default size is equal to the entire available free space at the current position.</p><p>The size may be followed by a multiplicative suffix: KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;).</p> <p><b>q</b></p>
<p>Quit the program. This will exit the program without writing any data to the disk.</p>
<p><b>r</b></p>
<p>Reduce or enlarge the current partition. <b>cfdisk</b> then prompts you for the new size of the partition. The default size is the current size. A partition marked as free space or marked as unusable cannot be resized.</p><p><b>Note that reducing the size of a partition might destroy data on that partition.</b></p> <p><b>s</b></p>
<p>Sort the partitions in ascending start-sector order. When deleting and adding partitions, it is likely that the numbering of the partitions will no longer match their order on the disk. This command restores that match.</p>
<p><b>t</b></p>
<p>Change the partition type. By default, new partitions are created as <i>Linux</i> partitions.</p>
<p><b>u</b></p>
<p>Dump the current in-memory partition table to an <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8)-compatible script file.</p><p>The script files are compatible between <b>cfdisk</b>, <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8) <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8) and other libfdisk applications. For more details see <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8).</p>
<p>It is also possible to load an sfdisk-script into <b>cfdisk</b> if there is no partition table on the device or when you start <b>cfdisk</b> with the <b>--zero</b> command-line option.</p> <p><b>W</b></p>
<p>Write the partition table to disk (you must enter an uppercase W). Since this might destroy data on the disk, you must either confirm or deny the write by entering `yes' or `no'. If you enter `yes', <b>cfdisk</b> will write the partition table to disk and then tell the kernel to re-read the partition table from the disk.</p><p>The re-reading of the partition table does not always work. In such a case you need to inform the kernel about any new partitions by using <b><a href="/docs/linux/man/8-partprobe/">partprobe</a></b>(8) or <b><a href="/docs/linux/man/8-partx/">partx</a></b>(8), or by rebooting the system.</p> <p><b>x</b></p>
<p>Toggle extra information about a partition.</p>
<p><i>Up Arrow</i>, <i>Down Arrow</i></p>
<p>Move the cursor to the previous or next partition. If there are more partitions than can be displayed on a screen, you can display the next (previous) set of partitions by moving down (up) at the last (first) partition displayed on the screen.</p>
<p><i>Left Arrow</i>, <i>Right Arrow</i></p>
<p>Select the preceding or the next menu item. Hitting <i>Enter</i> will execute the currently selected item.</p>
<p>All commands can be entered with either uppercase or lowercase letters (except for <b>W</b>rite). When in a submenu or at a prompt, you can hit the <i>Esc</i> key to return to the main menu.</p> <h2>COLORS</h2>
<p>The output colorization is implemented by <b>terminal-colors.d</b>(5) functionality. Implicit coloring can be disabled by an empty file</p> <p><i>/etc/terminal-colors.d/cfdisk.disable</i> <br/>
</p> <p>for the <b>cfdisk</b> command or for all tools by</p> <p><i>/etc/terminal-colors.d/disable</i> <br/>
</p> <p>Since version 2.41, the $NO_COLOR environment variable is also supported to disable output colorization unless explicitly enabled by a command-line option.</p>
<p>The user-specific <i>$XDG_CONFIG_HOME/terminal-colors.d</i> or <i>$HOME/.config/terminal-colors.d</i> overrides the global setting.</p>
<p>Note that the output colorization may be enabled by default, and in this case <i>terminal-colors.d</i> directories do not have to exist yet.</p>
<p><b>cfdisk</b> does not support color customization with a color-scheme file.</p> <h2>ENVIRONMENT</h2>
<p><b>CFDISK_DEBUG</b>=all</p>
<p>enables cfdisk debug output.</p>
<p><b>LIBFDISK_DEBUG</b>=all</p>
<p>enables libfdisk debug output.</p>
<p><b>LIBBLKID_DEBUG</b>=all</p>
<p>enables libblkid debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LOCK_BLOCK_DEVICE</b>=&lt;mode&gt;</p>
<p>use exclusive BSD lock. The mode is &quot;1&quot; or &quot;0&quot;. See <b>--lock</b> for more details.</p> <h2>AUTHORS</h2>
<p><i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p>
<p>The current <b>cfdisk</b> implementation is based on the original <b>cfdisk</b> from <i>Kevin E. Martin</i> &lt;martin@cs.unc.edu&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-parted/">parted</a></b>(8), <b><a href="/docs/linux/man/8-partprobe/">partprobe</a></b>(8), <b><a href="/docs/linux/man/8-partx/">partx</a></b>(8), <b><a href="/docs/linux/man/8-sfdisk/">sfdisk</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>cfdisk</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>

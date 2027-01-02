---
title: "dumpleases(1)"
name: "dumpleases"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumpleases/"
description: "BusyBox – The Swiss Army Knife of Embedded Linux"
---

<p>BusyBox – The Swiss Army Knife of Embedded Linux</p> <h2>SYNTAX</h2>
<pre> busybox &lt;applet&gt; [arguments...]  # or
 &lt;applet&gt; [arguments...]          # if symlinked
</pre> <h2>DESCRIPTION</h2>
<p>BusyBox combines tiny versions of many common UNIX utilities into a single small executable. It provides minimalist replacements for most of the utilities you usually find in GNU coreutils, util-linux, etc. The utilities in BusyBox generally have fewer options than their full-featured GNU cousins; however, the options that are included provide the expected functionality and behave very much like their GNU counterparts.</p>
<p>BusyBox has been written with size-optimization and limited resources in mind. It is also extremely modular so you can easily include or exclude commands (or features) at compile time. This makes it easy to customize your embedded systems. To create a working system, just add /dev, /etc, and a Linux kernel. BusyBox provides a fairly complete POSIX environment for any small or embedded system.</p>
<p>BusyBox is extremely configurable. This allows you to include only the components you need, thereby reducing binary size. Run 'make config' or 'make menuconfig' to select the functionality that you wish to enable. Then run 'make' to compile BusyBox using your configuration.</p>
<p>After the compile has finished, you should use 'make install' to install BusyBox. This will install the 'bin/busybox' binary, in the target directory specified by CONFIG_PREFIX. CONFIG_PREFIX can be set when configuring BusyBox, or you can specify an alternative location at install time (i.e., with a command line like 'make CONFIG_PREFIX=/tmp/foo install'). If you enabled any applet installation scheme (either as symlinks or hardlinks), these will also be installed in the location pointed to by CONFIG_PREFIX.</p> <h2>USAGE</h2>
<p>BusyBox is a multi-call binary. A multi-call binary is an executable program that performs the same job as more than one utility program. That means there is just a single BusyBox binary, but that single binary acts like a large number of utilities. This allows BusyBox to be smaller since all the built-in utility programs (we call them applets) can share code for many common operations.</p>
<p>You can also invoke BusyBox by issuing a command as an argument on the command line. For example, entering</p>

<pre>        /bin/busybox ls
</pre>
<p>will also cause BusyBox to behave as 'ls'.</p>
<p>Of course, adding '/bin/busybox' into every command would be painful. So most people will invoke BusyBox using links to the BusyBox binary.</p>
<p>For example, entering</p>

<pre>        ln -s /bin/busybox ls
        ./ls
</pre>
<p>will cause BusyBox to behave as 'ls' (if the 'ls' command has been compiled into BusyBox). Generally speaking, you should never need to make all these links yourself, as the BusyBox build system will do this for you when you run the 'make install' command.</p>
<p>If you invoke BusyBox with no arguments, it will provide you with a list of the applets that have been compiled into your BusyBox binary.</p> <h2>COMMON OPTIONS</h2>
<p>Most BusyBox applets support the <b>--help</b> argument to provide a terse runtime description of their behavior. If the CONFIG_FEATURE_VERBOSE_USAGE option has been enabled, more detailed usage information will also be available.</p> <h2>COMMANDS</h2>
<p>Currently available applets include:</p>
<p>[, [[, acpid, adjtimex, ar, arch, arp, arping, ascii, ash, awk, base64, basename, bc, blkdiscard, blkid, blockdev, brctl, bunzip2, bzcat, bzip2, cal, cat, chattr, chgrp, chmod, chown, chpasswd, chroot, chvt, clear, cmp, cp, cpio, crc32, crond, crontab, cttyhack, cut, date, dc, dd, deallocvt, depmod, devmem, df, diff, dirname, dmesg, dnsdomainname, dos2unix, dpkg, dpkg-deb, du, dumpkmap, dumpleases, echo, ed, egrep, env, expand, expr, factor, fallocate, false, fatattr, fdisk, fgrep, find, findfs, fold, free, freeramdisk, fsfreeze, fstrim, ftpget, ftpput, getfattr, getopt, getty, grep, groups, gunzip, gzip, halt, head, hexdump, hostid, hostname, httpd, hwclock, i2cdetect, i2cdump, i2cget, i2cset, i2ctransfer, id, ifconfig, ifdown, ifup, init, insmod, install, ionice, ip, ipcalc, kill, killall, klogd, last, less, link, linux32, linux64, linuxrc, ln, loadfont, loadkmap, logger, login, logname, logread, losetup, ls, lsattr, lsblk, lsmod, lsscsi, lzcat, lzma, lzop, md5sum, mdev, microcom, mim, mkdir, mkdosfs, mke2fs, mkfifo, mknod, mkpasswd, mkswap, mktemp, modinfo, modprobe, more, mount, mt, mv, nameif, nbd-client, nc, netstat, nl, nohup, nologin, nproc, nsenter, nslookup, nuke, od, openvt, partprobe, passwd, paste, patch, pidof, ping, ping6, pivot_root, poweroff, printf, ps, pwd, rdate, readlink, realpath, reboot, renice, reset, resize, resume, rev, rm, rmdir, rmmod, route, rpm, rpm2cpio, run-init, run-parts, sed, seq, setkeycodes, setpriv, setsid, sh, sha1sum, sha256sum, sha384sum, sha3sum, sha512sum, shred, shuf, sleep, sort, ssl_client, ssl_server, start-stop-daemon, stat, strings, stty, su, sulogin, svc, svok, swapoff, swapon, switch_root, sync, sysctl, syslogd, tac, tail, tar, taskset, tc, tee, telnet, test, tftp, time, timeout, top, touch, tr, traceroute, traceroute6, true, truncate, ts, tty, tunctl, ubirename, udhcpc, udhcpc6, udhcpd, uevent, umount, uname, uncompress, unexpand, uniq, unix2dos, unlink, unlzma, unshare, unxz, unzip, uptime, usleep, uudecode, uuencode, uuidgen, vconfig, vi, vmstat, w, watch, watchdog, wc, wget, which, who, whoami, xargs, xxd, xz, xzcat, yes, zcat</p> <h2>COMMAND DESCRIPTIONS</h2> <h3>acpid</h3>
<p>acpid [-df] [-c CONFDIR] [-l LOGFILE] [-a ACTIONFILE] [-M MAPFILE] [-e PROC_EVENT_FILE] [-p PIDFILE]</p>
<p>Listen to ACPI events and spawn specific helpers on event arrival</p>

<pre>        -d      Log to stderr, not log file (implies -f)
        -f      Run in foreground
        -c DIR  Config directory [/etc/acpi]
        -e FILE /proc event file [/proc/acpi/event]
        -l FILE Log file [/var/log/acpid.log]
        -p FILE Pid file [/var/run/acpid.pid]
        -a FILE Action file [/etc/acpid.conf]
        -M FILE Map file [/etc/acpi.map]
</pre>
<p>Accept and ignore compatibility options -g -m -s -S -v</p> <h3>adjtimex</h3>
<p>adjtimex [-q] [-o OFS] [-f FREQ] [-p TCONST] [-t TICK]</p>
<p>Read or set kernel time variables. See <b><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></b>(2)</p>

<pre>        -q      Quiet
        -o OFF  Time offset, microseconds
        -f FREQ Frequency adjust, integer kernel units (65536 is 1ppm)
        -t TICK Microseconds per tick, usually 10000
                (positive -t or -f values make clock run faster)
        -p TCONST
</pre> <h3>ar</h3>
<p>ar x|p|t [-ov] ARCHIVE [FILE]...</p>
<p>Extract or list FILEs from an ar archive</p>

<pre>        x       Extract
        p       Extract to stdout
        t       List
        -o      Restore mtime
        -v      Verbose
</pre> <h3>arch</h3>
<p>arch</p>
<p>Print system architecture</p> <h3>arp</h3>
<p>arp [-vn]	[-H HWTYPE] [-i IF] -a [HOSTNAME] [-v]		 [-i IF] -d HOSTNAME [pub] [-v]	[-H HWTYPE] [-i IF] -s HOSTNAME HWADDR [temp] [-v]	[-H HWTYPE] [-i IF] -s HOSTNAME HWADDR [netmask MASK] pub [-v]	[-H HWTYPE] [-i IF] -Ds HOSTNAME IFACE [netmask MASK] pub</p>
<p>Manipulate ARP cache</p>

<pre>        -a              Display (all) hosts
        -d              Delete ARP entry
        -s              Set new entry
        -v              Verbose
        -n              Don't resolve names
        -i IF           Network interface
        -D              Read HWADDR from IFACE
        -A,-p AF        Protocol family
        -H HWTYPE       Hardware address type
</pre> <h3>arping</h3>
<p>arping [-fqbDUA] [-c CNT] [-w TIMEOUT] [-I IFACE] [-s SRC_IP] DST_IP</p>
<p>Send ARP requests/replies</p>

<pre>        -f              Quit on first ARP reply
        -q              Quiet
        -b              Keep broadcasting, don't go unicast
        -D              Exit with 1 if DST_IP replies
        -U              Unsolicited ARP mode, update your neighbors
        -A              ARP answer mode, update your neighbors
        -c N            Stop after sending N ARP requests
        -w TIMEOUT      Seconds to wait for ARP reply
        -I IFACE        Interface to use (default eth0)
        -s SRC_IP       Sender IP address
        DST_IP          Target IP address
</pre> <h3>ash</h3>
<p>ash [-il] [-|+Cabefmnuvx] [-|+o OPT]... [-c 'SCRIPT' [ARG0 ARGS] | FILE ARGS | -s ARGS]</p>
<p>Unix shell interpreter</p> <h3>awk</h3>
<p>awk [OPTIONS] [AWK_PROGRAM] [FILE]...</p>

<pre>        -v VAR=VAL      Set variable
        -F SEP          Use SEP as field separator
        -f/-E FILE      Read program from FILE
        -e AWK_PROGRAM
</pre> <h3>base64</h3>
<p>base64 [-d] [-w COL] [FILE]</p>
<p>Base64 encode or decode FILE to standard output</p>

<pre>        -d      Decode data
        -w COL  Wrap lines at COL (default 76, 0 disables)
</pre> <h3>basename</h3>
<p>basename FILE [SUFFIX] | -a FILE... | -s SUFFIX FILE...</p>
<p>Strip directory path and SUFFIX from FILE</p>

<pre>        -a              All arguments are FILEs
        -s SUFFIX       Remove SUFFIX (implies -a)
</pre> <h3>bc</h3>
<p>bc [-sqlw] [FILE]...</p>
<p>Arbitrary precision calculator</p>

<pre>        -q      Quiet
        -l      Load standard library
        -s      Be POSIX compatible
        -w      Warn if extensions are used
</pre>
<p>$BC_LINE_LENGTH changes output width</p> <h3>blkdiscard</h3>
<p>blkdiscard [-o OFS] [-l LEN] [-s] DEVICE</p>
<p>Discard sectors on DEVICE</p>

<pre>        -o OFS  Byte offset into device
        -l LEN  Number of bytes to discard
        -s      Perform a secure discard
</pre> <h3>blkid</h3>
<p>blkid [BLOCKDEV]...</p>
<p>Print UUIDs of all filesystems</p> <h3>blockdev</h3>
<p>blockdev OPTION BLOCKDEV</p>

<pre>        --setro         Set ro
        --setrw         Set rw
        --getro         Get ro
        --getss         Get sector size
        --getbsz        Get block size
        --setbsz BYTES  Set block size
        --getsz         Get device size in 512-byte sectors
        --getsize64     Get device size in bytes
        --getra         Get readahead in 512-byte sectors
        --setra SECTORS Set readahead
        --flushbufs     Flush buffers
        --rereadpt      Reread partition table
</pre> <h3>brctl</h3>
<p>brctl COMMAND [BRIDGE [ARGS]]</p>
<p>Manage ethernet bridges Commands:</p>

<pre>        addbr BRIDGE            Create BRIDGE
        delbr BRIDGE            Delete BRIDGE
        addif BRIDGE IFACE      Add IFACE to BRIDGE
        delif BRIDGE IFACE      Delete IFACE from BRIDGE
</pre> <h3>bunzip2</h3>
<p>bunzip2 [-cfk] [FILE]...</p>
<p>Decompress FILEs (or stdin)</p>

<pre>        -c      Write to stdout
        -f      Force
        -k      Keep input files
        -t      Test integrity
</pre> <h3>bzcat</h3>
<p>bzcat [FILE]...</p>
<p>Decompress to stdout</p> <h3>bzip2</h3>
<p>bzip2 [-cfkdt123456789] [FILE]...</p>
<p>Compress FILEs (or stdin) with bzip2 algorithm</p>

<pre>        -1..9   Compression level
        -d      Decompress
        -c      Write to stdout
        -f      Force
        -k      Keep input files
        -t      Test integrity
</pre> <h3>cal</h3>
<p>cal [-jmy] [[MONTH] YEAR]</p>
<p>Display a calendar</p>

<pre>        -j      Use julian dates
        -m      Week starts on Monday
        -y      Display the entire year
</pre> <h3>cat</h3>
<p>cat [-nbvteA] [FILE]...</p>
<p>Print FILEs to stdout</p>

<pre>        -n      Number output lines
        -b      Number nonempty lines
        -v      Show nonprinting characters as ^x or M-x
        -t      ...and tabs as ^I
        -e      ...and end lines with $
        -A      Same as -vte
</pre> <h3>chattr</h3>
<p>chattr [-R] [-v VERSION] [-p PROJID] [-+=AacDdijsStTu] FILE...</p>
<p>Change ext2 file attributes</p>

<pre>        -R      Recurse
        -v NUM  Set version/generation number
        -p NUM  Set project number
Modifiers:
        -,+,=   Remove/add/set attributes
Attributes:
        A       No atime
        a       Append only
        C       No copy-on-write
        c       Compressed
        D       Synchronous dir updates
        d       Don't backup with dump
        E       Encrypted
        e       File uses extents
        F       Case-insensitive dir
        I       Indexed dir
        i       Immutable
        j       Write data to journal first
        N       File is stored in inode
        P       Hierarchical project ID dir
        S       Synchronous file updates
        s       Zero storage when deleted
        T       Top of dir hierarchy
        t       Don't tail-merge with other files
        u       Allow undelete
        V       Verity
</pre> <h3>chgrp</h3>
<p>chgrp [-RhLHPcvf]... GROUP FILE...</p>
<p>Change the group membership of FILEs to GROUP</p>

<pre>        -h      Affect symlinks instead of symlink targets
        -L      Traverse all symlinks to directories
        -H      Traverse symlinks on command line only
        -P      Don't traverse symlinks (default)
        -R      Recurse
        -c      List changed files
        -v      Verbose
        -f      Hide errors
</pre> <h3>chmod</h3>
<p>chmod [-Rcvf] MODE[,MODE]... FILE...</p>
<p>MODE is octal number (bit pattern sstrwxrwxrwx) or [ugoa]{+|-|=}[rwxXst]</p>

<pre>        -R      Recurse
        -c      List changed files
        -v      Verbose
        -f      Hide errors
</pre> <h3>chown</h3>
<p>chown [-RhLHPcvf]... USER[:[GRP]] FILE...</p>
<p>Change the owner and/or group of FILEs to USER and/or GRP</p>

<pre>        -h      Affect symlinks instead of symlink targets
        -L      Traverse all symlinks to directories
        -H      Traverse symlinks on command line only
        -P      Don't traverse symlinks (default)
        -R      Recurse
        -c      List changed files
        -v      Verbose
        -f      Hide errors
</pre> <h3>chpasswd</h3>
<p>chpasswd [-me] [-c ALG] [-R DIR]</p>
<p>Read user:password from stdin and update /etc/passwd</p>

<pre>        -e      Supplied passwords are in encrypted form
        -m      Encrypt using md5, not des
        -c ALG  des,md5,sha256/512,yescrypt (default )
        -R DIR  Directory to chroot into
</pre> <h3>chroot</h3>
<p>chroot NEWROOT [PROG ARGS]</p>
<p>Run PROG with root directory set to NEWROOT</p> <h3>chvt</h3>
<p>chvt N</p>
<p>Change the foreground virtual terminal to /dev/ttyN</p> <h3>clear</h3>
<p>clear</p>
<p>Clear screen</p> <h3>cmp</h3>
<p>cmp [-l|s] [-n NUM] FILE1 [FILE2 [SKIP1 [SKIP2]]]</p>
<p>Compare FILE1 with FILE2 (or stdin)</p>

<pre>        -l      Show decimal offset and octal byte value for differing bytes,
                don't stop on first mismatch
        -s      Quiet
        -n NUM  Compare at most NUM bytes
</pre> <h3>cp</h3>
<p>cp [-arPLHpfinlsTu] SOURCE DEST or: cp [-arPLHpfinlsu] SOURCE... { -t DIRECTORY | DIRECTORY }</p>
<p>Copy SOURCEs to DEST</p>

<pre>        -a      Same as -dpR
        -R,-r   Recurse
        -d,-P   Preserve symlinks (default if -R)
        -L      Follow all symlinks
        -H      Follow symlinks on command line
        -p      Preserve file attributes if possible
        -f      Overwrite
        -i      Prompt before overwrite
        -n      Don't overwrite
        -l,-s   Create (sym)links
        -T      Refuse to copy if DEST is a directory
        -t DIR  Copy all SOURCEs into DIR
        -u      Copy only newer files
</pre> <h3>cpio</h3>
<p>cpio [-dmvu] [-F FILE] [-R USER[:GRP]] [-H newc] [-tio] [EXTR_FILE]...</p>
<p>Extract (-i) or list (-t) files from a cpio archive on stdin, or take file list from stdin and create an archive (-o)</p>
<p>Main operation mode:</p>

<pre>        -t      List
        -i      Extract EXTR_FILEs (or all)
        -o      Create (requires -H newc)
Options:
        -H newc Archive format
        -d      Make leading directories
        -m      Restore mtime
        -v      Verbose
        -u      Overwrite
        -F FILE Input (-t,-i,-p) or output (-o) file
        -R USER[:GRP]   Set owner of created files
        -L      Dereference symlinks
        -0      NUL terminated input
        --ignore-devno
        --renumber-inodes
</pre> <h3>crc32</h3>
<p>crc32 FILE...</p>
<p>Calculate CRC32 checksum of FILEs</p> <h3>crond</h3>
<p>crond [-fbS] [-l N] [-L LOGFILE] [-c DIR]</p>

<pre>        -f      Foreground
        -b      Background (default)
        -S      Log to syslog (default)
        -l N    Set log level. Most verbose 0, default 8
        -L FILE Log to FILE
        -c DIR  Cron dir. Default:/var/spool/cron/crontabs
</pre> <h3>crontab</h3>
<p>crontab [-c DIR] [-u USER] [-ler]|[FILE]</p>

<pre>        -c      Crontab directory
        -u      User
        -l      List crontab
        -e      Edit crontab
        -r      Delete crontab
        FILE    Replace crontab by FILE ('-': stdin)
</pre> <h3>cttyhack</h3>
<p>cttyhack [PROG ARGS]</p>
<p>Give PROG a controlling tty if possible. Example for /etc/inittab (for busybox init): 	::respawn:/bin/cttyhack /bin/sh Giving controlling tty to shell running with PID 1: 	$ exec cttyhack sh Starting interactive shell from boot shell script:</p>

<pre>        setsid cttyhack sh
</pre> <h3>cut</h3>
<p>cut {-b|c LIST | -f|F LIST [-d SEP] [-s]} [-D] [-O SEP] [FILE]...</p>
<p>Print selected fields from FILEs to stdout</p>

<pre>        -b LIST Output only bytes from LIST
        -c LIST Output only characters from LIST
        -d SEP  Input field delimiter (default -f TAB, -F run of whitespace)
        -f LIST Print only these fields (-d is single char)
        -F LIST Print only these fields (-d is regex)
        -s      Drop lines with no delimiter (else print them in full)
        -D      Don't sort ranges; line without delimiters has one field
        --output-delimiter SEP  Output field delimiter
        -n      Ignored
</pre> <h3>date</h3>
<p>date [OPTIONS] [+FMT] [[-s] TIME]</p>
<p>Display time (using +FMT), or set time</p>

<pre>        -u              Work in UTC (don't convert to local time)
        [-s] TIME       Set time to TIME
        -d TIME         Display TIME, not 'now'
        -D FMT          FMT (strptime format) for -s/-d TIME conversion
        -r FILE         Display last modification time of FILE
        -R              Output RFC-2822 date
        -I[SPEC]        Output ISO-8601 date
                        SPEC=date (default), hours, minutes, seconds or ns
</pre>
<p>Recognized TIME formats:</p>

<pre>        @seconds_since_1970
        hh:mm[:ss]
        [YYYY.]MM.DD-hh:mm[:ss]
        YYYY-MM-DD hh:mm[:ss]
        [[[[[YY]YY]MM]DD]hh]mm[.ss]
        'date TIME' form accepts MMDDhhmm[[YY]YY][.ss] instead
</pre> <h3>dc</h3>
<p>dc [-x] [-eSCRIPT]... [-fFILE]... [FILE]...</p>
<p>Tiny RPN calculator. Operations: Arithmetic: + - * / % ^ ~ - divide with remainder | - modular exponentiation v - square root p - print top of the stack without popping f - print entire stack k - pop the value and set precision i - pop the value and set input radix o - pop the value and set output radix Examples: dc -e'2 2 + p' -&gt; 4, dc -e'8 8 * 2 2 + / p' -&gt; 16</p> <h3>dd</h3>
<p>dd [if=FILE] [of=FILE] [ibs=N obs=N/bs=N] [count=N] [skip=N] [seek=N] 	[conv=notrunc|noerror|sync|fsync] [iflag=skip_bytes|count_bytes|fullblock|direct] [oflag=seek_bytes|append|direct]</p>
<p>Copy a file with converting and formatting</p>

<pre>        if=FILE         Read from FILE instead of stdin
        of=FILE         Write to FILE instead of stdout
        bs=N            Read and write N bytes at a time
        ibs=N           Read N bytes at a time
        obs=N           Write N bytes at a time
        count=N         Copy only N input blocks
        skip=N          Skip N input blocks
        seek=N          Skip N output blocks
        conv=notrunc    Don't truncate output file
        conv=noerror    Continue after read errors
        conv=sync       Pad blocks with zeros
        conv=fsync      Physically write data out before finishing
        conv=swab       Swap every pair of bytes
        iflag=skip_bytes        skip=N is in bytes
        iflag=count_bytes       count=N is in bytes
        oflag=seek_bytes        seek=N is in bytes
        iflag=direct    O_DIRECT input
        oflag=direct    O_DIRECT output
        iflag=fullblock Read full blocks
        oflag=append    Open output in append mode
        status=noxfer   Suppress rate output
        status=none     Suppress all output
</pre>
<p>N may be suffixed by c (1), w (2), b (512), kB (1000), k (1024), MB, M, GB, G</p> <h3>deallocvt</h3>
<p>deallocvt [N]</p>
<p>Deallocate unused virtual terminal /dev/ttyN</p> <h3>depmod</h3>
<p>depmod [-n] [-b BASE] [VERSION] [MODFILES]...</p>
<p>Generate modules.dep, alias, and symbols files</p>

<pre>        -b BASE Use BASE/lib/modules/VERSION
        -n      Dry run: print files to stdout
</pre> <h3>devmem</h3>
<p>devmem ADDRESS [WIDTH [VALUE]]</p>
<p>Read/write from physical address</p>

<pre>        ADDRESS Address to act upon
        WIDTH   Width (8/16/...)
        VALUE   Data to be written
</pre> <h3>df</h3>
<p>df [-PkmhTai] [-B SIZE] [-t TYPE] [FILESYSTEM]...</p>
<p>Print filesystem usage statistics</p>

<pre>        -P      POSIX output format
        -k      1024-byte blocks (default)
        -m      1M-byte blocks
        -h      Human readable (e.g. 1K 243M 2G)
        -T      Print filesystem type
        -t TYPE Print only mounts of this type
        -a      Show all filesystems
        -i      Inodes
        -B SIZE Blocksize
</pre> <h3>diff</h3>
<p>diff [-abBdiNqrTstw] [-L LABEL] [-S FILE] [-U LINES] FILE1 FILE2</p>
<p>Compare files line by line and output the differences between them. This implementation supports unified diffs only.</p>

<pre>        -a      Treat all files as text
        -b      Ignore changes in the amount of whitespace
        -B      Ignore changes whose lines are all blank
        -d      Try hard to find a smaller set of changes
        -i      Ignore case differences
        -L      Use LABEL instead of the filename in the unified header
        -N      Treat absent files as empty
        -q      Output only whether files differ
        -r      Recurse
        -S      Start with FILE when comparing directories
        -T      Make tabs line up by prefixing a tab when necessary
        -s      Report when two files are the same
        -t      Expand tabs to spaces in output
        -U      Output LINES lines of context
        -w      Ignore all whitespace
</pre> <h3>dirname</h3>
<p>dirname FILENAME</p>
<p>Strip non-directory suffix from FILENAME</p> <h3>dmesg</h3>
<p>dmesg [-cr] [-n LEVEL] [-s SIZE]</p>
<p>Print or control the kernel ring buffer</p>

<pre>        -c              Clear ring buffer after printing
        -n LEVEL        Set console logging level
        -s SIZE         Buffer size
        -r              Print raw message buffer
</pre> <h3>dos2unix</h3>
<p>dos2unix [-ud] [FILE]</p>
<p>Convert FILE in-place from DOS to Unix format. When no file is given, use stdin/stdout.</p>

<pre>        -u      dos2unix
        -d      unix2dos
</pre> <h3>dpkg</h3>
<p>dpkg [-ilCPru] [-F OPT] PACKAGE</p>
<p>Install, remove and manage Debian packages</p>

<pre>        -i,--install    Install the package
        -l,--list       List of installed packages
        --configure     Configure an unpackaged package
        -P,--purge      Purge all files of a package
        -r,--remove     Remove all but the configuration files for a package
        --unpack        Unpack a package, but don't configure it
        --force-depends Ignore dependency problems
        --force-confnew Overwrite existing config files when installing
        --force-confold Keep old config files when installing
</pre> <h3>dpkg-deb</h3>
<p>dpkg-deb [-cefxX] FILE [DIR]</p>
<p>Perform actions on Debian packages (.deb)</p>

<pre>        -c      List files
        -f      Print control fields
        -e      Extract control files to DIR (default: ./DEBIAN)
        -x      Extract files to DIR (no default)
        -X      Verbose extract
</pre> <h3>du</h3>
<p>du [-aHLdclsxhmk] [FILE]...</p>
<p>Summarize disk space used for FILEs (or directories)</p>

<pre>        -a      Show file sizes too
        -b      Apparent size (including holes)
        -L      Follow all symlinks
        -H      Follow symlinks on command line
        -d N    Limit output to directories (and files with -a) of depth &lt; N
        -c      Show grand total
        -l      Count sizes many times if hard linked
        -s      Display only a total for each argument
        -x      Skip directories on different filesystems
        -h      Sizes in human readable format (e.g., 1K 243M 2G)
        -m      Sizes in megabytes
        -k      Sizes in kilobytes (default)
</pre> <h3>dumpkmap</h3>
<p>dumpkmap &gt; keymap</p>
<p>Print a binary keyboard translation table to stdout</p> <h3>dumpleases</h3>
<p>dumpleases [-r|-a] [-d] [-f LEASEFILE]</p>
<p>Display DHCP leases granted by udhcpd</p>

<pre>        -f FILE Lease file
        -r      Show remaining time
        -a      Show expiration time
        -d      Show time in seconds
</pre> <h3>echo</h3>
<p>echo [-neE] [ARG]...</p>
<p>Print ARGs to stdout</p>

<pre>        -n      No trailing newline
        -e      Interpret backslash escapes (\t=tab etc)
        -E      Don't interpret backslash escapes (default)
</pre> <h3>ed</h3>
<p>ed [-p PROMPT] [-s] [FILE]</p> <h3>env</h3>
<p>env [-i0] [-u NAME]... [-] [NAME=VALUE]... [PROG ARGS]</p>
<p>Print current environment or run PROG after setting up environment</p>

<pre>        -, -i   Start with empty environment
        -0      NUL terminated output
        -u NAME Remove variable from environment
</pre> <h3>expand</h3>
<p>expand [-i] [-t N] [FILE]...</p>
<p>Convert tabs to spaces, writing to stdout</p>

<pre>        -i      Don't convert tabs after non blanks
        -t      Tabstops every N chars
</pre> <h3>expr</h3>
<p>expr EXPRESSION</p>
<p>Print the value of EXPRESSION</p>
<p>EXPRESSION may be:</p>

<pre>        ARG1 | ARG2     ARG1 if it is neither null nor 0, otherwise ARG2
        ARG1 &amp; ARG2     ARG1 if neither argument is null or 0, otherwise 0
        ARG1 &lt; ARG2     1 if ARG1 is less than ARG2, else 0. Similarly:
        ARG1 &lt;= ARG2
        ARG1 = ARG2
        ARG1 != ARG2
        ARG1 &gt;= ARG2
        ARG1 &gt; ARG2
        ARG1 + ARG2     Sum of ARG1 and ARG2. Similarly:
        ARG1 - ARG2
        ARG1 * ARG2
        ARG1 / ARG2
        ARG1 % ARG2
        STRING : REGEXP         Anchored pattern match of REGEXP in STRING
        match STRING REGEXP     Same as STRING : REGEXP
        substr STRING POS LEN   Substring of STRING, POS counts from 1
        index STRING CHARS      Index in STRING where any CHARS is found, or 0
        length STRING           Length of STRING
        quote TOKEN             Interpret TOKEN as a string, even if
                                it is a keyword like 'match' or an
                                operator like '/'
        (EXPRESSION)            Value of EXPRESSION
</pre>
<p>Beware that many operators need to be escaped or quoted for shells. Comparisons are arithmetic if both ARGs are numbers, else lexicographical. Pattern matches return the string matched between \( and \) or null; if \( and \) are not used, they return the number of characters matched or 0.</p> <h3>factor</h3>
<p>factor [NUMBER]...</p>
<p>Print prime factors</p> <h3>fallocate</h3>
<p>fallocate [-o OFS] -l LEN FILE</p>
<p>Preallocate space for FILE</p>

<pre>        -o OFS  Offset of range
        -l LEN  Length of range
</pre> <h3>fatattr</h3>
<p>fatattr [-+rhsvda] FILE...</p>
<p>Change file attributes on FAT filesystem</p>

<pre>        -       Clear attributes
        +       Set attributes
        r       Read only
        h       Hidden
        s       System
        v       Volume label
        d       Directory
        a       Archive
</pre> <h3>fdisk</h3>
<p>fdisk [-ul] [-C CYLINDERS] [-H HEADS] [-S SECTORS] [-b SSZ] [-t PARTTYPE] DISK</p>
<p>Change partition table</p>

<pre>        -u              Start and End are in sectors (instead of cylinders)
        -l              Show partition table for each DISK, then exit
        -b 2048         (for certain MO disks) use 2048-byte sectors
        -T PARTTYPE     Force 'dos' partition if 'gpt' also present
        -C CYLINDERS    Set number of cylinders/heads/sectors
        -H HEADS        Typically 255
        -S SECTORS      Typically 63
</pre> <h3>find</h3>
<p>find [-HL] [PATH]... [OPTIONS] [ACTIONS]</p>
<p>Search for files and perform actions on them. First failed action stops processing of current file. Defaults: PATH is current directory, action is '-print'</p>

<pre>        -L,-follow      Follow symlinks
        -H              ...on command line only
        -xdev           Don't descend directories on other filesystems
        -maxdepth N     Descend at most N levels. -maxdepth 0 applies
                        actions to command line arguments only
        -mindepth N     Don't act on first N levels
        -depth          Act on directory *after* traversing it
</pre>
<p>Actions:</p>

<pre>        ( ACTIONS )     Group actions for -o / -a
        ! ACT           Invert ACT's success/failure
        ACT1 [-a] ACT2  If ACT1 fails, stop, else do ACT2
        ACT1 -o ACT2    If ACT1 succeeds, stop, else do ACT2
                        Note: -a has higher priority than -o
        -name PATTERN   Match file name (w/o directory name) to PATTERN
        -iname PATTERN  Case insensitive -name
        -path PATTERN   Match path to PATTERN
        -ipath PATTERN  Case insensitive -path
        -regex PATTERN  Match path to regex PATTERN
        -type X         File type is X (one of: f,d,l,b,c,s,p)
        -executable     File is executable
        -perm MASK      At least one mask bit (+MASK), all bits (-MASK),
                        or exactly MASK bits are set in file's mode
        -mtime DAYS     mtime is greater than (+N), less than (-N),
                        or exactly N days in the past
        -atime DAYS     atime +N/-N/N days in the past
        -ctime DAYS     ctime +N/-N/N days in the past
        -mmin MINS      mtime is greater than (+N), less than (-N),
                        or exactly N minutes in the past
        -amin MINS      atime +N/-N/N minutes in the past
        -cmin MINS      ctime +N/-N/N minutes in the past
        -newer FILE     mtime is more recent than FILE's
        -inum N         File has inode number N
        -samefile FILE  File is same as FILE
        -user NAME/ID   File is owned by given user
        -group NAME/ID  File is owned by given group
        -size N[bck]    File size is N (c:bytes,k:kbytes,b:512 bytes(def.))
                        +/-N: file size is bigger/smaller than N
        -links N        Number of links is greater than (+N), less than (-N),
                        or exactly N
        -empty          Match empty file/directory
        -prune          If current file is directory, don't descend into it
If none of the following actions is specified, -print is assumed
        -print          Print file name
        -print0         Print file name, NUL terminated
        -exec CMD ARG ; Run CMD with all instances of {} replaced by
                        file name. Fails if CMD exits with nonzero
        -exec CMD ARG + Run CMD with {} replaced by list of file names
        -ok CMD ARG ;   Prompt and run CMD with {} replaced
        -quit           Exit
</pre> <h3>findfs</h3>
<p>findfs LABEL=label | UUID=uuid</p>
<p>Find filesystem device based on label or UUID</p> <h3>fold</h3>
<p>fold [-bs] [-w WIDTH] [FILE]...</p>
<p>Wrap input lines in FILEs (or stdin), writing to stdout</p>

<pre>        -b      Count bytes rather than columns
        -s      Break at spaces
        -w      Use WIDTH columns instead of 80
</pre> <h3>free</h3>
<p>free [-bkmgh]</p>
<p>Display free and used memory</p> <h3>freeramdisk</h3>
<p>freeramdisk DEVICE</p>
<p>Free all memory used by the specified ramdisk</p> <h3>fsfreeze</h3>
<p>fsfreeze --[un]freeze MOUNTPOINT</p>
<p>Flush and halt writes to MOUNTPOINT</p> <h3>fstrim</h3>
<p>fstrim [OPTIONS] MOUNTPOINT</p>

<pre>        -o OFFSET       Offset in bytes to discard from
        -l LEN          Bytes to discard
        -m MIN          Minimum extent length
        -v              Print number of discarded bytes
</pre> <h3>ftpget</h3>
<p>ftpget [OPTIONS] HOST [LOCAL_FILE] REMOTE_FILE</p>
<p>Download a file via FTP</p>

<pre>        -c      Continue previous transfer
        -v      Verbose
        -u USER Username
        -p PASS Password
        -P PORT
</pre> <h3>ftpput</h3>
<p>ftpput [OPTIONS] HOST [REMOTE_FILE] LOCAL_FILE</p>
<p>Upload a file to a FTP server</p>

<pre>        -v      Verbose
        -u USER Username
        -p PASS Password
        -P PORT
</pre> <h3>getfattr</h3>
<p>getfattr [-h] {-d|-n ATTR} FILE...</p>
<p>Get extended attributes</p>

<pre>        -h              Do not follow symlinks
        -d              Dump all attributes
        -n ATTR         Get attribute ATTR
</pre> <h3>getopt</h3>
<p>getopt [OPTIONS] [--] OPTSTRING PARAMS</p>

<pre>        -a              Allow long options starting with single -
        -l LOPT[,...]   Long options to recognize
        -n PROGNAME     The name under which errors are reported
        -o OPTSTRING    Short options to recognize
        -q              No error messages on unrecognized options
        -Q              No normal output
        -s SHELL        Set shell quoting conventions
        -T              Version test (exits with 4)
        -u              Don't quote output
</pre>
<p>Example:</p>
<p>O=`getopt -l bb: -- ab:c:: &quot;$@&quot;` || exit 1 eval set -- &quot;$O&quot; while true; do 	case &quot;$1&quot; in 	-a)	echo A; shift;; -b|--bb) echo &quot;B:'$2'&quot;; shift 2;; 	-c)	case &quot;$2&quot; in &quot;&quot;)	echo C; shift 2;; 		*)	echo &quot;C:'$2'&quot;; shift 2;; esac;; 	--)	shift; break;; 	*)	echo Error; exit 1;; 	esac done</p> <h3>getty</h3>
<p>getty [OPTIONS] BAUD_RATE[,BAUD_RATE]... TTY [TERMTYPE]</p>
<p>Open TTY, prompt for login name, then invoke /bin/login</p>

<pre>        -h              Enable hardware RTS/CTS flow control
        -L              Set CLOCAL (ignore Carrier Detect state)
        -m              Get baud rate from modem's CONNECT status message
        -n              Don't prompt for login name
        -w              Wait for CR or LF before sending /etc/issue
        -i              Don't display /etc/issue
        -f ISSUE_FILE   Display ISSUE_FILE instead of /etc/issue
        -l LOGIN        Invoke LOGIN instead of /bin/login
        -t SEC          Terminate after SEC if no login name is read
        -I INITSTR      Send INITSTR before anything else
        -H HOST         Log HOST into the utmp file as the hostname
</pre>
<p>BAUD_RATE of 0 leaves it unchanged</p> <h3>grep</h3>
<p>grep [-HhnlLoqvsrRiwFEz] [-m N] [-A|B|C N] { PATTERN | -e PATTERN... | -f FILE... } [FILE]...</p>
<p>Search for PATTERN in FILEs (or stdin)</p>

<pre>        -H      Add 'filename:' prefix
        -h      Do not add 'filename:' prefix
        -n      Add 'line_no:' prefix
        -l      Show only names of files that match
        -L      Show only names of files that don't match
        -c      Show only count of matching lines
        -o      Show only the matching part of line
        -q      Quiet. Return 0 if PATTERN is found, 1 otherwise
        -v      Select non-matching lines
        -s      Suppress open and read errors
        -r      Recurse
        -R      Recurse and dereference symlinks
        -i      Ignore case
        -w      Match whole words only
        -x      Match whole lines only
        -F      PATTERN is a literal (not regexp)
        -E      PATTERN is an extended regexp
        -z      NUL terminated input
        -m N    Match up to N times per file
        -A N    Print N lines of trailing context
        -B N    Print N lines of leading context
        -C N    Same as '-A N -B N'
        -e PTRN Pattern to match
        -f FILE Read pattern from file
</pre> <h3>groups</h3>
<p>groups [USER]</p>
<p>Print the groups USER is in</p> <h3>gunzip</h3>
<p>gunzip [-cfkt] [FILE]...</p>
<p>Decompress FILEs (or stdin)</p>

<pre>        -c      Write to stdout
        -f      Force
        -k      Keep input files
        -t      Test integrity
</pre> <h3>gzip</h3>
<p>gzip [-cfkdt] [FILE]...</p>
<p>Compress FILEs (or stdin)</p>

<pre>        -d      Decompress
        -c      Write to stdout
        -f      Force
        -k      Keep input files
        -t      Test integrity
</pre> <h3>halt</h3>
<p>halt [-d DELAY] [-nfw]</p>
<p>Halt the system</p>

<pre>        -d SEC  Delay interval
        -n      Do not sync
        -f      Force (don't go through init)
        -w      Only write a wtmp record
</pre> <h3>head</h3>
<p>head [OPTIONS] [FILE]...</p>
<p>Print first 10 lines of FILEs (or stdin). With more than one FILE, precede each with a filename header.</p>

<pre>        -n N[bkm]       Print first N lines
        -n -N[bkm]      Print all except N last lines
        -c [-]N[bkm]    Print first N bytes
                        (b:*512 k:*1024 m:*1024^2)
        -q              Never print headers
        -v              Always print headers
</pre> <h3>hexdump</h3>
<p>hexdump [-bcdoxCv] [-e FMT] [-f FMT_FILE] [-n LEN] [-s OFS] [FILE]...</p>
<p>Display FILEs (or stdin) in a user specified format</p>

<pre>        -b              1-byte octal display
        -c              1-byte character display
        -d              2-byte decimal display
        -o              2-byte octal display
        -x              2-byte hex display
        -C              hex+ASCII 16 bytes per line
        -v              Show all (no dup folding)
        -e FORMAT_STR   Example: '16/1 &quot;%02x|&quot;&quot;\n&quot;'
        -f FORMAT_FILE
        -n LENGTH       Show only first LENGTH bytes
        -s OFFSET       Skip OFFSET bytes
</pre> <h3>hostid</h3>
<p>hostid</p>
<p>Print out a unique 32-bit identifier for the machine</p> <h3>hostname</h3>
<p>hostname [-sidf] [HOSTNAME | -F FILE]</p>
<p>Show or set hostname or DNS domain name</p>

<pre>        -s      Short
        -i      Addresses for the hostname
        -d      DNS domain name
        -f      Fully qualified domain name
        -F FILE Use FILE's content as hostname
</pre> <h3>httpd</h3>
<p>httpd [-ifv[v]] [-c CONFFILE] [-p [IP:]PORT] [-M MAXCONN] [-K KILLSEC] [-u USER[:GRP]] [-r REALM] [-h HOME] or httpd -d/-e/-m STRING</p>
<p>Listen for incoming HTTP requests</p>

<pre>        -i              Inetd mode
        -f              Run in foreground
        -v[v]           Verbose
        -p [IP:]PORT    Bind to IP:PORT (default *:80)
        -M NUM          Pause if NUM connections are open (default 256)
        -K NUM          Kill CGIs after NUM seconds
        -u USER[:GRP]   Set uid/gid after binding to port
        -r REALM        Authentication Realm for Basic Authentication
        -h HOME         Home directory (default .)
        -c FILE         Configuration file (default {/etc,HOME}/httpd.conf)
        -m STRING       MD5 crypt STRING
        -e STRING       HTML encode STRING
        -d STRING       URL decode STRING
</pre> <h3>hwclock</h3>
<p>hwclock [-ul] [-f DEV] [-s|-w|--systz|--param-get PARAM|--param-set PARAM=VAL]</p>
<p>Show or set hardware clock (RTC)</p>

<pre>        -f DEV  Use this device (e.g. /dev/rtc2)
        -u      Assume RTC is kept in UTC
        -l      Assume RTC is kept in local time
                (if neither is given, read from /etc/adjtime)
        -s      Set system time from RTC
        -w      Set RTC from system time
        --systz Set in-kernel timezone, correct system time
                if RTC is kept in local time
        --param-get PARAM       Get RTC parameter
        --param-set PARAM=VAL   Set RTC parameter
</pre> <h3>i2cdetect</h3>
<p>i2cdetect -l | -F I2CBUS | [-ya] [-q|-r] I2CBUS [FIRST LAST]</p>
<p>Detect I2C chips</p>

<pre>        -l      List installed buses
        -F BUS# List functionalities on this bus
        -y      Disable interactive mode
        -a      Force scanning of non-regular addresses
        -q      Use smbus quick write commands for probing (default)
        -r      Use smbus read byte commands for probing
        FIRST and LAST limit probing range
</pre> <h3>i2cdump</h3>
<p>i2cdump [-fy] [-r FIRST-LAST] BUS ADDR [MODE]</p>
<p>Examine I2C registers</p>

<pre>        I2CBUS  I2C bus number
        ADDRESS 0x03-0x77
MODE is:
        b       Byte (default)
        w       Word
        W       Word on even register addresses
        i       I2C block
        s       SMBus block
        c       Consecutive byte
        Append p for SMBus PEC
        -f      Force access
        -y      Disable interactive mode
        -r      Limit the number of registers being accessed
</pre> <h3>i2cget</h3>
<p>i2cget [-fy] BUS CHIP-ADDRESS [DATA-ADDRESS [MODE]]</p>
<p>Read from I2C/SMBus chip registers</p>

<pre>        I2CBUS  I2C bus number
        ADDRESS 0x03-0x77
MODE is:
        b       Read byte data (default)
        w       Read word data
        c       Write byte/read byte
        Append p for SMBus PEC
        -f      Force access
        -y      Disable interactive mode
</pre> <h3>i2cset</h3>
<p>i2cset [-fy] [-m MASK] BUS CHIP-ADDRESS DATA-ADDRESS [VALUE] ... [MODE]</p>
<p>Set I2C registers</p>

<pre>        I2CBUS  I2C bus number
        ADDRESS 0x03-0x77
MODE is:
        c       Byte, no value
        b       Byte data (default)
        w       Word data
        i       I2C block data
        s       SMBus block data
        Append p for SMBus PEC
        -f      Force access
        -y      Disable interactive mode
        -r      Read back and compare the result
        -m MASK Mask specifying which bits to write
</pre> <h3>i2ctransfer</h3>
<p>i2ctransfer [-fay] I2CBUS { rLENGTH[@ADDR] | wLENGTH[@ADDR] DATA...}...</p>
<p>Read/write I2C data in one transfer</p>

<pre>        -f      Force access to busy addresses
        -a      Force access to non-regular addresses
        -y      Disable interactive mode
</pre> <h3>id</h3>
<p>id [-ugGnr] [USER]</p>
<p>Print information about USER or the current user</p>

<pre>        -u      User ID
        -g      Group ID
        -G      Supplementary group IDs
        -n      Print names instead of numbers
        -r      Print real ID instead of effective ID
</pre> <h3>ifconfig</h3>
<p>ifconfig [-a] [IFACE] [ADDRESS]</p>
<p>Configure a network interface</p>

<pre>        [add ADDRESS[/PREFIXLEN]]
        [del ADDRESS[/PREFIXLEN]]
        [[-]broadcast [ADDRESS]] [[-]pointopoint [ADDRESS]]
        [netmask ADDRESS] [dstaddr ADDRESS]
        [outfill NN] [keepalive NN]
        [hw ether|infiniband ADDRESS] [metric NN] [mtu NN]
        [[-]trailers] [[-]arp] [[-]allmulti]
        [multicast] [[-]promisc] [txqueuelen NN] [[-]dynamic]
        [mem_start NN] [io_addr NN] [irq NN]
        [up|down] ...
</pre> <h3>ifdown</h3>
<p>ifdown [-nmvf] [-i FILE] -a | IFACE...</p>

<pre>        -a      Deconfigure all interfaces
        -i FILE Use FILE instead of /etc/network/interfaces
        -n      Dry run
                (note: doesn't disable mappings)
        -m      Don't run any mappings
        -v      Print out what would happen before doing it
        -f      Force
</pre> <h3>ifup</h3>
<p>ifup [-nmvf] [-i FILE] -a | IFACE...</p>

<pre>        -a      Configure all interfaces
        -i FILE Use FILE instead of /etc/network/interfaces
        -n      Dry run
                (note: doesn't disable mappings)
        -m      Don't run any mappings
        -v      Print out what would happen before doing it
        -f      Force
</pre> <h3>init</h3>
<p>init</p>
<p>Init is the first process started during boot. It never exits. It (re)spawns children according to /etc/inittab. Signals:</p>
<p>HUP: reload /etc/inittab TSTP: stop respawning until CONT QUIT: re-exec another init USR1/TERM/USR2/INT: run halt/reboot/poweroff/Ctrl-Alt-Del script</p> <h3>insmod</h3>
<p>insmod FILE [SYMBOL=VALUE]...</p>
<p>Load kernel module</p> <h3>install</h3>
<p>install [-cdDsp] [-o USER] [-g GRP] [-m MODE] [-t DIR] [SOURCE]... DEST</p>
<p>Copy files and set attributes</p>

<pre>        -c      Just copy (default)
        -d      Create directories
        -D      Create leading target directories
        -s      Strip symbol table
        -p      Preserve date
        -o USER Set ownership
        -g GRP  Set group ownership
        -m MODE Set permissions
        -t DIR  Install to DIR
</pre> <h3>ionice</h3>
<p>ionice [-c 1-3] [-n 0-7] [-t] { -p PID | PROG ARGS }</p>
<p>Change I/O priority and class</p>

<pre>        -c N    Class. 1:realtime 2:best-effort 3:idle
        -n N    Priority
        -t      Ignore errors
</pre> <h3>ip</h3>
<p>ip [OPTIONS] address|route|link|tunnel|neigh|rule [ARGS]</p>
<p>OPTIONS := -f[amily] inet|inet6|link | -o[neline]</p>
<p>ip addr add|del IFADDR dev IFACE | show|flush [dev IFACE] [to PREFIX] ip route list|flush|add|del|change|append|replace|test ROUTE ip link set IFACE [up|down] [arp on|off] [multicast on|off] 	[promisc on|off] [mtu NUM] [name NAME] [qlen NUM] [address MAC] 	[master IFACE | nomaster] [netns PID] [type TYPE ARGS] ip tunnel add|change|del|show [NAME] 	[mode ipip|gre|sit] [remote ADDR] [local ADDR] [ttl TTL] ip neigh show|flush [to PREFIX] [dev DEV] [nud STATE] ip rule [list] | add|del SELECTOR ACTION</p> <h3>ipcalc</h3>
<p>ipcalc [-bnmphs] ADDRESS[/PREFIX] [NETMASK]</p>
<p>Calculate and display network settings from IP address</p>

<pre>        -b      Broadcast address
        -n      Network address
        -m      Default netmask for IP
        -p      Prefix for IP/NETMASK
        -h      Resolved host name
        -s      No error messages
</pre> <h3>kill</h3>
<p>kill [-l] [-SIG] PID...</p>
<p>Send a signal (default: TERM) to given PIDs</p>

<pre>        -l      List all signal names and numbers
</pre> <h3>killall</h3>
<p>killall [-lq] [-SIG] PROCESS_NAME...</p>
<p>Send a signal (default: TERM) to given processes</p>

<pre>        -l      List all signal names and numbers
        -q      Don't complain if no processes were killed
</pre> <h3>klogd</h3>
<p>klogd [-c N] [-n]</p>
<p>Log kernel messages to syslog</p>

<pre>        -c N    Print to console messages more urgent than prio N (1-8)
        -n      Run in foreground
</pre> <h3>last</h3>
<p>last</p>
<p>Show listing of the last users that logged into the system</p> <h3>less</h3>
<p>less [-EFIMmNSRh~] [FILE]...</p>
<p>View FILE (or stdin) one screenful at a time</p>

<pre>        -E      Quit once the end of a file is reached
        -F      Quit if entire file fits on first screen
        -I      Ignore case in all searches
        -M,-m   Display status line with line numbers
                and percentage through the file
        -N      Prefix line number to each line
        -S      Truncate long lines
        -R      Remove color escape codes in input
        -~      Suppress ~s displayed past EOF
</pre> <h3>link</h3>
<p>link FILE LINK</p>
<p>Create hard LINK to FILE</p> <h3>ln</h3>
<p>ln [-sfnbtv] [-S SUF] TARGET... LINK|DIR</p>
<p>Create a link LINK or DIR/TARGET to the specified TARGET(s)</p>

<pre>        -s      Make symlinks instead of hardlinks
        -f      Remove existing destinations
        -n      Don't dereference symlinks - treat like normal file
        -b      Make a backup of the target (if exists) before link operation
        -S SUF  Use suffix instead of ~ when making backup files
        -T      Treat LINK as a file, not DIR
        -v      Verbose
</pre> <h3>loadfont</h3>
<p>loadfont &lt; font</p>
<p>Load a console font from stdin</p> <h3>loadkmap</h3>
<p>loadkmap &lt; keymap</p>
<p>Load a binary keyboard translation table from stdin</p> <h3>logger</h3>
<p>logger [-s] [-t TAG] [-p PRIO] [MESSAGE]</p>
<p>Write MESSAGE (or stdin) to syslog</p>

<pre>        -s      Log to stderr as well as the system log
        -t TAG  Log using the specified tag (defaults to user name)
        -p PRIO Priority (number or FACILITY.LEVEL pair)
</pre> <h3>login</h3>
<p>login [-p] [-h HOST] [[-f] USER]</p>
<p>Begin a new session on the system</p>

<pre>        -f      Don't authenticate (user already authenticated)
        -h HOST Host user came from (for network logins)
        -p      Preserve environment
</pre>
<p>$LOGIN_TIMEOUT		Seconds (default 60, 0 - disable)</p> <h3>logname</h3>
<p>logname</p>
<p>Print the name of the current user</p> <h3>logread</h3>
<p>logread [-fF]</p>
<p>Show messages in syslogd's circular buffer</p>

<pre>        -f      Output data as log grows
        -F      Same as -f, but dump buffer first
</pre> <h3>losetup</h3>
<p>losetup [-rP] [-o OFS] {-f|LOOPDEV} FILE: associate loop devices losetup -c LOOPDEV: reread file size 	losetup -d LOOPDEV: disassociate losetup -a: show status 	losetup -f: show next free loop device</p>

<pre>        -o OFS  Start OFS bytes into FILE
        -P      Scan for partitions
        -r      Read-only
        -f      Show/use next free loop device
</pre> <h3>ls</h3>
<p>ls [-1AaCxdLHRFplinshrSXvctu] [-w WIDTH] [FILE]...</p>
<p>List directory contents</p>

<pre>        -1      One column output
        -a      Include names starting with .
        -A      Like -a, but exclude . and ..
        -x      List by lines
        -d      List directory names, not contents
        -L      Follow symlinks
        -H      Follow symlinks on command line
        -R      Recurse
        -p      Append / to directory names
        -F      Append indicator (one of */=@|) to names
        -l      Long format
        -i      List inode numbers
        -n      List numeric UIDs and GIDs instead of names
        -s      List allocated blocks
        -lc     List ctime
        -lu     List atime
        --full-time     List full date/time
        -h      Human readable sizes (1K 243M 2G)
        --group-directories-first
        -S      Sort by size
        -X      Sort by extension
        -v      Sort by version
        -t      Sort by mtime
        -tc     Sort by ctime
        -tu     Sort by atime
        -r      Reverse sort order
        -w N    Format N columns wide
        --color[={always,never,auto}]
</pre> <h3>lsattr</h3>
<p>lsattr [-Radlpv] [FILE]...</p>
<p>List ext2 file attributes</p>

<pre>        -R      Recurse
        -a      Include names starting with .
        -d      List directory names, not contents
        -l      List long flag names
        -p      List project ID
        -v      List version/generation number
</pre> <h3>lsblk</h3>
<p>lsblk [BLOCKDEV]...</p>
<p>List block devices</p> <h3>lsmod</h3>
<p>lsmod</p>
<p>List loaded kernel modules</p> <h3>lzcat</h3>
<p>lzcat [FILE]...</p>
<p>Decompress to stdout</p> <h3>lzma</h3>
<p>lzma -d [-cfk] [FILE]...</p>
<p>Decompress FILEs (or stdin)</p>

<pre>        -d      Decompress
        -c      Write to stdout
        -f      Force
        -k      Keep input files
        -t      Test integrity
</pre> <h3>lzop</h3>
<p>lzop [-cfUvd123456789CF] [FILE]...</p>

<pre>        -1..9   Compression level
        -d      Decompress
        -c      Write to stdout
        -f      Force
        -U      Delete input files
        -v      Verbose
        -F      Don't store or verify checksum
        -C      Also write checksum of compressed block
</pre> <h3>md5sum</h3>
<p>md5sum [-c[sw]] [FILE]...</p>
<p>Print or check MD5 checksums</p>

<pre>        -c      Check sums against list in FILEs
        -s      Don't output anything, status code shows success
        -w      Warn about improperly formatted checksum lines
</pre> <h3>mdev</h3>
<p>mdev [-vS] { [-s] | [-df] }</p>

<pre>        -v      Verbose
        -S      Log to syslog too
        -s      Scan /sys and populate /dev
        -d      Daemon, listen on netlink
        -f      Run in foreground
</pre>
<p>Bare mdev is a kernel hotplug helper. To activate it: 	echo /sbin/mdev &gt;/proc/sys/kernel/hotplug</p>
<p>It uses /etc/mdev.conf with lines 	[-][ENV=regex;]...DEVNAME UID:GID PERM [&gt;|=PATH]|[!] [@|$|*PROG] where DEVNAME is device name regex, @major,minor[-minor2], or environment variable regex. A common use of the latter is to load modules for hotplugged devices:</p>

<pre>        $MODALIAS=.* 0:0 660 @modprobe &quot;$MODALIAS&quot;
</pre>
<p>If /dev/mdev.seq file exists, mdev will wait for its value to match $SEQNUM variable. This prevents plug/unplug races. To activate this feature, create empty /dev/mdev.seq at boot.</p>
<p>If /dev/mdev.log file exists, debug log will be appended to it.</p> <h3>microcom</h3>
<p>microcom [-d DELAY_MS] [-t TIMEOUT_MS ] [-s SPEED] [-X] TTY</p>
<p>Copy bytes from stdin to TTY and from TTY to stdout</p>

<pre>        -d DELAY        Wait up to DELAY ms for TTY output before sending
                        every next byte to it
        -t TIMEOUT      Exit if both stdin and TTY are silent for TIMEOUT ms
        -s SPEED        Set serial line to SPEED
        -X              Disable special meaning of NUL and Ctrl-X from stdin
</pre> <h3>mim</h3>
<p>mim [-f FILE] [SHELL_OPTIONS] [TARGET] ...</p>
<p>Run a script from a Makefile-like specification file</p>

<pre>        -f FILE         Spec file (default Mimfile)
</pre> <h3>mkdir</h3>
<p>mkdir [-m MODE] [-p] DIRECTORY...</p>
<p>Create DIRECTORY</p>

<pre>        -m MODE Mode
        -p      No error if exists; make parent directories as needed
</pre> <h3>mkdosfs</h3>
<p>mkdosfs [-v] [-n LABEL] BLOCKDEV [KBYTES]</p>
<p>Make a FAT32 filesystem</p>

<pre>        -v      Verbose
        -n LBL  Volume label
</pre> <h3>mke2fs</h3>
<p>mke2fs [-Fn] [-b BLK_SIZE] [-i INODE_RATIO] [-I INODE_SIZE] [-m RESERVED_PERCENT] [-L LABEL] BLOCKDEV [KBYTES]</p>

<pre>        -b BLK_SIZE     Block size, bytes
        -F              Force
        -i RATIO        Max number of files is filesystem_size / RATIO
        -I BYTES        Inode size (min 128)
        -L LBL          Volume label
        -m PERCENT      Percent of blocks to reserve for admin
        -n              Dry run
</pre> <h3>mkfifo</h3>
<p>mkfifo [-m MODE] NAME</p>
<p>Create named pipe</p>

<pre>        -m MODE Mode (default a=rw)
</pre> <h3>mknod</h3>
<p>mknod [-m MODE] NAME TYPE [MAJOR MINOR]</p>
<p>Create a special file (block, character, or pipe)</p>

<pre>        -m MODE Creation mode (default a=rw)
TYPE:
        b       Block device
        c or u  Character device
        p       Named pipe (MAJOR MINOR must be omitted)
</pre> <h3>mkpasswd</h3>
<p>mkpasswd [-P FD] [-m TYPE] [-S SALT] [PASSWORD] [SALT]</p>
<p>Print <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) hashed PASSWORD</p>

<pre>        -P N    Read password from fd N
        -m TYPE des,md5,sha256/512,yescrypt (default )
        -S SALT
</pre> <h3>mkswap</h3>
<p>mkswap [-L LBL] BLOCKDEV [KBYTES]</p>
<p>Prepare BLOCKDEV to be used as swap partition</p>

<pre>        -L LBL  Label
</pre> <h3>mktemp</h3>
<p>mktemp [-dt] [-p DIR] [TEMPLATE]</p>
<p>Create a temporary file with name based on TEMPLATE and print its name. TEMPLATE must end with XXXXXX (e.g. [/dir/]nameXXXXXX). Without TEMPLATE, -t tmp.XXXXXX is assumed.</p>

<pre>        -d      Make directory, not file
        -q      Fail silently on errors
        -t      Prepend base directory name to TEMPLATE
        -p DIR  Use DIR as a base directory (implies -t)
        -u      Do not create anything; print a name
</pre>
<p>Base directory is: -p DIR, else $TMPDIR, else /tmp</p> <h3>modinfo</h3>
<p>modinfo [-adlpn0] [-F keyword] MODULE</p>

<pre>        -a              Shortcut for '-F author'
        -d              Shortcut for '-F description'
        -l              Shortcut for '-F license'
        -p              Shortcut for '-F parm'
        -F keyword      Keyword to look for
        -0              NUL terminated output
</pre> <h3>modprobe</h3>
<p>modprobe [-alrqvsDb] MODULE [SYMBOL=VALUE]...</p>

<pre>        -a      Load multiple MODULEs
        -l      List (MODULE is a pattern)
        -r      Remove MODULE (stacks) or do autoclean
        -q      Quiet
        -v      Verbose
        -s      Log to syslog
        -D      Show dependencies
        -b      Apply blacklist to module names too
</pre> <h3>more</h3>
<p>more [FILE]...</p>
<p>View FILE (or stdin) one screenful at a time</p> <h3>mount</h3>
<p>mount [OPTIONS] [-o OPT] DEVICE NODE</p>
<p>Mount a filesystem. Filesystem autodetection requires /proc.</p>

<pre>        -a              Mount all filesystems in fstab
        -f              Dry run
        -i              Don't run mount helper
        -r              Read-only mount
        -t FSTYPE[,...] Filesystem type(s)
        -T FILE         Read FILE instead of /etc/fstab
        -O OPT          Mount only filesystems with option OPT (-a only)
-o OPT:
        loop            Ignored (loop devices are autodetected)
        [a]sync         Writes are [a]synchronous
        [no]atime       Disable/enable updates to inode access times
        [no]diratime    Disable/enable atime updates to directories
        [no]relatime    Disable/enable atime updates relative to modification time
        [no]dev         (Dis)allow use of special device files
        [no]exec        (Dis)allow use of executable files
        [no]suid        (Dis)allow set-user-id-root programs
        [r]shared       Convert [recursively] to a shared subtree
        [r]slave        Convert [recursively] to a slave subtree
        [r]private      Convert [recursively] to a private subtree
        [un]bindable    Make mount point [un]able to be bind mounted
        [r]bind         Bind a file or directory [recursively] to another location
        move            Relocate an existing mount point
        remount         Remount a mounted filesystem, changing flags
        ro              Same as -r
</pre>
<p>There are filesystem-specific -o flags.</p> <h3>mt</h3>
<p>mt [-f DEVICE] OPCODE VALUE</p>
<p>Control magnetic tape drive operation</p>
<p>Opcodes:</p>
<p>bsf bsfm bsr bss datacompression drvbuffer eof eom erase fsf fsfm fsr fss load lock mkpart nop offline ras1 ras2 ras3 reset retension rewind rewoffline seek setblk setdensity setpart tell unload unlock weof wset</p> <h3>mv</h3>
<p>mv [-finT] SOURCE DEST or: mv [-fin] SOURCE... { -t DIRECTORY | DIRECTORY }</p>
<p>Rename SOURCE to DEST, or move SOURCEs to DIRECTORY</p>

<pre>        -f      Don't prompt before overwriting
        -i      Interactive, prompt before overwrite
        -n      Don't overwrite an existing file
        -T      Refuse to move if DEST is a directory
        -t DIR  Move all SOURCEs into DIR
</pre> <h3>nameif</h3>
<p>nameif [-s] [-c FILE] [IFNAME HWADDR]...</p>
<p>Rename network interface while it in the down state. The device with address HWADDR is renamed to IFNAME.</p>

<pre>        -c FILE Configuration file (default: /etc/mactab)
        -s      Log to syslog
</pre> <h3>nbd-client</h3>
<p>nbd-client { [-b BLKSIZE] [-N NAME] [-t SEC] [-p] HOST [PORT] | -d } BLOCKDEV</p>
<p>Connect to HOST and provide network block device on BLOCKDEV</p> <h3>nc</h3>
<p>nc [-iN] [-wN] [-l] [-p PORT] [-f FILE|IPADDR PORT] [-e PROG]</p>
<p>Open a pipe to IP:PORT or FILE</p>

<pre>        -l      Listen mode, for inbound connects
                (use -ll with -e for persistent server)
        -p PORT Local port
        -w SEC  Connect timeout
        -i SEC  Delay interval for lines sent
        -f FILE Use file (ala /dev/ttyS0) instead of network
        -e PROG Run PROG after connect
</pre> <h3>netstat</h3>
<p>netstat [-ral] [-tuwx] [-en]</p>
<p>Display networking information</p>

<pre>        -r      Routing table
        -a      All sockets
        -l      Listening sockets
                Else: connected sockets
        -t      TCP sockets
        -u      UDP sockets
        -w      Raw sockets
        -x      Unix sockets
                Else: all socket types
        -e      Other/more information
        -n      Don't resolve names
</pre> <h3>nl</h3>
<p>nl [OPTIONS] [FILE]...</p>
<p>Write FILEs to standard output with line numbers added</p>

<pre>        -b STYLE        Which lines to number - a: all, t: nonempty, n: none
        -i N            Line number increment
        -s STRING       Use STRING as line number separator
        -v N            Start from N
        -w N            Width of line numbers
</pre> <h3>nohup</h3>
<p>nohup PROG ARGS</p>
<p>Run PROG immune to hangups, with output to a non-tty</p> <h3>nologin</h3>
<p>nologin</p>
<p>Politely refuse a login</p> <h3>nproc</h3>
<p>nproc [--all] [--ignore=N]</p>
<p>Print number of available CPUs</p>

<pre>        --all           Number of installed CPUs
        --ignore=N      Exclude N CPUs
</pre> <h3>nsenter</h3>
<p>nsenter [OPTIONS] [PROG ARGS]</p>

<pre>        -t PID          Target process to get namespaces from
        -m[FILE]        Enter mount namespace
        -u[FILE]        Enter UTS namespace (hostname etc)
        -i[FILE]        Enter System V IPC namespace
        -n[FILE]        Enter network namespace
        -p[FILE]        Enter pid namespace
        -U[FILE]        Enter user namespace
        -S UID          Set uid in entered namespace
        -G GID          Set gid in entered namespace
        --preserve-credentials  Don't touch uids or gids
        -r[DIR]         Set root directory
        -w[DIR]         Set working directory
        -F              Don't fork before exec'ing PROG
</pre> <h3>nslookup</h3>
<p>nslookup [-type=QUERY_TYPE] [-debug] HOST [DNS_SERVER]</p>
<p>Query DNS about HOST</p>
<p>QUERY_TYPE: soa,ns,a,aaaa,cname,mx,txt,ptr,srv,any</p> <h3>nuke</h3>
<p>nuke DIR...</p>
<p>Remove DIRs</p> <h3>od</h3>
<p>od [-abcdfhilovxs] [-t TYPE] [-A RADIX] [-N SIZE] [-j SKIP] [-S MINSTR] [-w WIDTH] [FILE]...</p>
<p>Print FILEs (or stdin) unambiguously, as octal bytes by default</p> <h3>openvt</h3>
<p>openvt [-c N] [-sw] [PROG ARGS]</p>
<p>Start PROG on a new virtual terminal</p>

<pre>        -c N    Use specified VT
        -s      Switch to the VT
        -w      Wait for PROG to exit
</pre> <h3>partprobe</h3>
<p>partprobe DEVICE...</p>
<p>Ask kernel to rescan partition table</p> <h3>passwd</h3>
<p>passwd [-a ALG] [-dlu] [USER]</p>
<p>Change USER's password (default: current user)</p>

<pre>        -a ALG  des,md5,sha256/512,yescrypt (default )
        -d      Set password to ''
        -l      Lock (disable) account
        -u      Unlock (enable) account
</pre> <h3>paste</h3>
<p>paste [-d LIST] [-s] [FILE]...</p>
<p>Paste lines from each input file, separated with tab</p>

<pre>        -d LIST Use delimiters from LIST, not tab
        -s      Serial: one file at a time
</pre> <h3>patch</h3>
<p>patch [-RNE] [-p N] [-i DIFF] [ORIGFILE [PATCHFILE]]</p>

<pre>        -p N    Strip N leading components from file names
        -i DIFF Read DIFF instead of stdin
        -R      Reverse patch
        -N      Ignore already applied patches
        -E      Remove output files if they become empty
        --dry-run       Don't actually change files
</pre> <h3>pidof</h3>
<p>pidof [NAME]...</p>
<p>List PIDs of all processes with names that match NAMEs</p> <h3>ping</h3>
<p>ping [OPTIONS] HOST</p>
<p>Send ICMP ECHO_REQUESTs to HOST</p>

<pre>        -4,-6           Force IP or IPv6 name resolution
        -c CNT          Send only CNT pings
        -s SIZE         Send SIZE data bytes in packets (default 56)
        -i SECS         Interval
        -A              Ping as soon as reply is received
        -t TTL          Set TTL
        -I IFACE/IP     Source interface or IP address
        -W SEC          Seconds to wait for the first response (default 10)
                        (after all -c CNT packets are sent)
        -w SEC          Seconds until ping exits (default:infinite)
                        (can exit earlier with -c CNT)
        -q              Quiet, only display output at start/finish
        -p HEXBYTE      Payload pattern
</pre> <h3>ping6</h3>
<p>ping6 [OPTIONS] HOST</p>
<p>Send ICMP ECHO_REQUESTs to HOST</p>

<pre>        -c CNT          Send only CNT pings
        -s SIZE         Send SIZE data bytes in packets (default 56)
        -i SECS         Interval
        -A              Ping as soon as reply is received
        -I IFACE/IP     Source interface or IP address
        -W SEC          Seconds to wait for the first response (default 10)
                        (after all -c CNT packets are sent)
        -w SEC          Seconds until ping exits (default:infinite)
                        (can exit earlier with -c CNT)
        -q              Quiet, only display output at start/finish
        -p HEXBYTE      Payload pattern
</pre> <h3>pivot_root</h3>
<p>pivot_root NEW_ROOT PUT_OLD</p>
<p>Move the current root file system to PUT_OLD and make NEW_ROOT the new root file system</p> <h3>poweroff</h3>
<p>poweroff [-d DELAY] [-nf]</p>
<p>Halt and shut off power</p>

<pre>        -d SEC  Delay interval
        -n      Do not sync
        -f      Force (don't go through init)
</pre> <h3>printf</h3>
<p>printf FORMAT [ARG]...</p>
<p>Format and print ARG(s) according to FORMAT (a-la C printf)</p> <h3>ps</h3>
<p>ps [-o COL1,COL2=HEADER] [-T]</p>
<p>Show list of processes</p>

<pre>        -o COL1,COL2=HEADER     Select columns for display
        -T                      Show threads
</pre> <h3>pwd</h3>
<p>pwd</p>
<p>Print the full filename of the current working directory</p> <h3>rdate</h3>
<p>rdate [-s/-p] HOST</p>
<p>Set and print time from HOST using RFC 868</p>

<pre>        -s      Only set system time
        -p      Only print time
</pre> <h3>readlink</h3>
<p>readlink [-fnv] FILE</p>
<p>Display the value of a symlink</p>

<pre>        -n      Don't add newline
        -f      Canonicalize by following all symlinks
        -v      Verbose
</pre> <h3>realpath</h3>
<p>realpath FILE...</p>
<p>Print absolute pathnames of FILEs</p> <h3>reboot</h3>
<p>reboot [-d DELAY] [-nf]</p>
<p>Reboot the system</p>

<pre>        -d SEC  Delay interval
        -n      Do not sync
        -f      Force (don't go through init)
</pre> <h3>renice</h3>
<p>renice [-n] PRIORITY [[-p|g|u] ID...]...</p>
<p>Change scheduling priority of a running process</p>

<pre>        -n      Add PRIORITY to current nice value
                Without -n, nice value is set to PRIORITY
        -p      Process ids (default)
        -g      Process group ids
        -u      Process user names
</pre> <h3>reset</h3>
<p>reset</p>
<p>Reset terminal (ESC codes) and termios (signals, buffering, echo)</p> <h3>resize</h3>
<p>resize</p>
<p>Resize the screen</p> <h3>resume</h3>
<p>resume BLOCKDEV [OFFSET]</p>
<p>Restore system state from 'suspend-to-disk' data in BLOCKDEV</p> <h3>rev</h3>
<p>rev [FILE]...</p>
<p>Reverse lines of FILE</p> <h3>rm</h3>
<p>rm [-irf] FILE...</p>
<p>Remove (unlink) FILEs</p>

<pre>        -i      Always prompt before removing
        -f      Never prompt
        -R,-r   Recurse
</pre> <h3>rmdir</h3>
<p>rmdir [-p] DIRECTORY...</p>
<p>Remove DIRECTORY if it is empty</p>

<pre>        -p      Include parents
        --ignore-fail-on-non-empty
</pre> <h3>rmmod</h3>
<p>rmmod [-wfa] [MODULE]...</p>
<p>Unload kernel modules</p>

<pre>        -w      Wait until the module is no longer used
        -f      Force unload
        -a      Remove all unused modules (recursively)
</pre> <h3>route</h3>
<p>route [-ne] [-A inet[6]] [{add|del} [-net|-host] TARGET [netmask MASK] 	[gw GATEWAY] [metric N] [mss BYTES] [window BYTES] [reject] [IFACE]]</p>
<p>Show or edit kernel routing tables</p>

<pre>        -n      Don't resolve names
        -e      Display other/more information
        -A inet[6]      Select address family
</pre> <h3>rpm</h3>
<p>rpm -i PACKAGE.rpm; rpm -qp[ildc] PACKAGE.rpm</p>
<p>Manipulate RPM packages</p>
<p>Commands:</p>

<pre>        -i      Install package
        -qp     Query package
        -qpi    Show information
        -qpl    List contents
        -qpd    List documents
        -qpc    List config files
</pre> <h3>rpm2cpio</h3>
<p>rpm2cpio PACKAGE.rpm</p>
<p>Output a cpio archive of the rpm file</p> <h3>run-init</h3>
<p>run-init [-d CAP,CAP...] [-n] [-c CONSOLE_DEV] NEW_ROOT NEW_INIT [ARGS]</p>
<p>Free initramfs and switch to another root fs:</p>
<p>chroot to NEW_ROOT, delete all in /, move NEW_ROOT to /, execute NEW_INIT. PID must be 1. NEW_ROOT must be a mountpoint.</p>

<pre>        -c DEV  Reopen stdio to DEV after switch
        -d CAPS Drop capabilities
        -n      Dry run
</pre> <h3>run-parts</h3>
<p>run-parts [-a ARG]... [-u UMASK] [--reverse] [--test] [--exit-on-error] DIRECTORY</p>
<p>Run a bunch of scripts in DIRECTORY</p>

<pre>        -a ARG          Pass ARG as argument to scripts
        -u UMASK        Set UMASK before running scripts
        --reverse       Reverse execution order
        --test          Dry run
        --exit-on-error Exit if a script exits with non-zero
</pre> <h3>sed</h3>
<p>sed [-i[SFX]] [-nrE] [-f FILE]... [-e CMD]... [FILE]... or: sed [-i[SFX]] [-nrE] CMD [FILE]...</p>

<pre>        -e CMD  Add CMD to sed commands to be executed
        -f FILE Add FILE contents to sed commands to be executed
        -i[SFX] Edit files in-place (otherwise write to stdout)
                Optionally back files up, appending SFX
        -n      Suppress automatic printing of pattern space
        -r,-E   Use extended regex syntax
</pre>
<p>If no -e or -f, the first non-option argument is the sed command string. Remaining arguments are input files (stdin if none).</p> <h3>seq</h3>
<p>seq [-w] [-s SEP] [FIRST [INC]] LAST</p>
<p>Print numbers from FIRST to LAST, in steps of INC. FIRST, INC default to 1.</p>

<pre>        -w      Pad with leading zeros
        -s SEP  String separator
</pre> <h3>setkeycodes</h3>
<p>setkeycodes { SCANCODE KEYCODE }...</p>
<p>Modify kernel's scancode-to-keycode map, allowing unusual keyboards to generate usable keycodes.</p>
<p>SCANCODE is either xx or e0xx (hexadecimal), KEYCODE is decimal.</p> <h3>setpriv</h3>
<p>setpriv [OPTIONS] PROG ARGS</p>
<p>Run PROG with different privilege settings</p>
<p>-d,--dump		Show current capabilities --nnp,--no-new-privs	Ignore setuid/setgid bits and file capabilities --inh-caps CAP,CAP	Set inheritable capabilities --ambient-caps CAP,CAP	Set ambient capabilities</p> <h3>setsid</h3>
<p>setsid [-c] PROG ARGS</p>
<p>Run PROG in a new session. PROG will have no controlling terminal and will not be affected by keyboard signals (^C etc).</p>

<pre>        -c      Set controlling terminal to stdin
</pre> <h3>sh</h3>
<p>sh [-il] [-|+Cabefmnuvx] [-|+o OPT]... [-c 'SCRIPT' [ARG0 ARGS] | FILE ARGS | -s ARGS]</p>
<p>Unix shell interpreter</p> <h3>sha1sum</h3>
<p>sha1sum [-c[sw]] [FILE]...</p>
<p>Print or check SHA1 checksums</p>

<pre>        -c      Check sums against list in FILEs
        -s      Don't output anything, status code shows success
        -w      Warn about improperly formatted checksum lines
</pre> <h3>sha256sum</h3>
<p>sha256sum [-c[sw]] [FILE]...</p>
<p>Print or check SHA256 checksums</p>

<pre>        -c      Check sums against list in FILEs
        -s      Don't output anything, status code shows success
        -w      Warn about improperly formatted checksum lines
</pre> <h3>sha384sum</h3>
<p>sha384sum [-c[sw]] [FILE]...</p>
<p>Print or check SHA384 checksums</p>

<pre>        -c      Check sums against list in FILEs
        -s      Don't output anything, status code shows success
        -w      Warn about improperly formatted checksum lines
</pre> <h3>sha3sum</h3>
<p>sha3sum [-c[sw]] [-a BITS] [FILE]...</p>
<p>Print or check SHA3 checksums</p>

<pre>        -c      Check sums against list in FILEs
        -s      Don't output anything, status code shows success
        -w      Warn about improperly formatted checksum lines
        -a BITS 224 (default), 256, 384, 512
</pre> <h3>sha512sum</h3>
<p>sha512sum [-c[sw]] [FILE]...</p>
<p>Print or check SHA512 checksums</p>

<pre>        -c      Check sums against list in FILEs
        -s      Don't output anything, status code shows success
        -w      Warn about improperly formatted checksum lines
</pre> <h3>shred</h3>
<p>shred [-fuz] [-n N] [-s SIZE] FILE...</p>
<p>Overwrite/delete FILEs</p>

<pre>        -f      Chmod to ensure writability
        -s SIZE Size to write
        -n N    Overwrite N times (default 3)
        -z      Final overwrite with zeros
        -u      Remove file
</pre> <h3>shuf</h3>
<p>shuf [-n NUM] [-o FILE] [-z] [FILE | -e [ARG...] | -i L-H]</p>
<p>Randomly permute lines</p>

<pre>        -n NUM  Output at most NUM lines
        -o FILE Write to FILE, not standard output
        -z      NUL terminated output
        -e      Treat ARGs as lines
        -i L-H  Treat numbers L-H as lines
</pre> <h3>sleep</h3>
<p>sleep [N]...</p>
<p>Pause for a time equal to the total of the args given, where each arg can have an optional suffix of (s)econds, (m)inutes, (h)ours, or (d)ays</p> <h3>sort</h3>
<p>sort [-nrughMcszbdfiokt] [-o FILE] [-k START[.OFS][OPTS][,END[.OFS][OPTS]] [-t CHAR] [FILE]...</p>
<p>Sort lines of text</p>

<pre>        -o FILE Output to FILE
        -c      Check whether input is sorted
        -b      Ignore leading blanks
        -f      Ignore case
        -i      Ignore unprintable characters
        -d      Dictionary order (blank or alphanumeric only)
        -n      Sort numbers
        -g      General numerical sort
        -h      Sort human readable numbers (2K 1G)
        -M      Sort month
        -V      Sort version
        -t CHAR Field separator
        -k N[,M] Sort by Nth field
        -r      Reverse sort order
        -s      Stable (don't sort ties alphabetically)
        -u      Suppress duplicate lines
        -z      NUL terminated input and output
</pre> <h3>ssl_client</h3>
<p>ssl_client [-n SNI] { -s FD [-r FD] | HOST | -e PROG ARGS }</p> <h3>ssl_server</h3>
<p>ssl_server -f PRIVKEY_CERT.pem PROG ARGSInetd-style TLS server</p>

<pre>        -f PEMFILE      HAProxy-style CRT file
</pre> <h3>start-stop-daemon</h3>
<p>start-stop-daemon -S|-K [OPTIONS] [-- ARGS]</p>
<p>Search for matching processes, and then -S: start a process unless a matching process is found -K: stop all matching processes</p>
<p>Process matching:</p>

<pre>        -u USERNAME|UID Match only this user's processes
        -n NAME         Match processes with NAME
                        in comm field in /proc/PID/stat
        -x EXECUTABLE   Match processes with this command
                        in /proc/PID/cmdline
        -p FILE         Match a process with PID from FILE
        All specified conditions must match
-S only:
        -x EXECUTABLE   Program to run
        -a NAME         Zeroth argument
        -b              Background
        -O FILE         Append stdout and stderr to FILE
        -N N            Change nice level
        -c USER[:[GRP]] Change user/group
        -d DIR          Change to DIR
        -m              Write PID to pidfile specified by -p
-K only:
        -s SIG          Signal to send
        -t              Match only, exit with 0 if found
Other:
        -o              Exit with status 0 if nothing is done
        -v              Verbose
        -q              Quiet
</pre> <h3>stat</h3>
<p>stat [-ltf] [-c FMT] FILE...</p>
<p>Display file (default) or filesystem status</p>

<pre>        -c FMT  Use the specified format
        -f      Display filesystem status
        -L      Follow links
        -t      Terse display
</pre>
<p>FMT sequences for files:</p>

<pre> %a     Access rights in octal
 %A     Access rights in human readable form
 %b     Number of blocks allocated (see %B)
 %B     Size in bytes of each block reported by %b
 %d     Device number in decimal
 %D     Device number in hex
 %f     Raw mode in hex
 %F     File type
 %g     Group ID
 %G     Group name
 %h     Number of hard links
 %i     Inode number
 %n     File name
 %N     File name, with -&gt; TARGET if symlink
 %o     I/O block size
 %s     Total size in bytes
 %t     Major device type in hex
 %T     Minor device type in hex
 %u     User ID
 %U     User name
 %x     Time of last access
 %X     Time of last access as seconds since Epoch
 %y     Time of last modification
 %Y     Time of last modification as seconds since Epoch
 %z     Time of last change
 %Z     Time of last change as seconds since Epoch
</pre>
<p>FMT sequences for file systems:</p>

<pre> %a     Free blocks available to non-superuser
 %b     Total data blocks
 %c     Total file nodes
 %d     Free file nodes
 %f     Free blocks
 %i     File System ID in hex
 %l     Maximum length of filenames
 %n     File name
 %s     Block size (for faster transfer)
 %S     Fundamental block size (for block counts)
 %t     Type in hex
 %T     Type in human readable form
</pre> <h3>strings</h3>
<p>strings [-fo] [-t o|d|x] [-n LEN] [FILE]...</p>
<p>Display printable strings in a binary file</p>

<pre>        -f              Precede strings with filenames
        -o              Precede strings with octal offsets
        -t o|d|x        Precede strings with offsets in base 8/10/16
        -n LEN          At least LEN characters form a string (default 4)
</pre> <h3>stty</h3>
<p>stty [-a|g] [-F DEVICE] [SETTING]...</p>
<p>Without arguments, prints baud rate, line discipline, and deviations from stty sane</p>

<pre>        -F DEVICE       Open device instead of stdin
        -a              Print all current settings in human-readable form
        -g              Print in stty-readable form
        [SETTING]       See manpage
</pre> <h3>su</h3>
<p>su [-lmp] [-s SH] [-] [USER [FILE ARGS | -c 'CMD' [ARG0 ARGS]]]</p>
<p>Run shell under USER (by default, root)</p>

<pre>        -,-l    Clear environment, go to home dir, run shell as login shell
        -p,-m   Do not set new $HOME, $SHELL, $USER, $LOGNAME
        -c CMD  Command to pass to 'sh -c'
        -s SH   Shell to use instead of user's default
</pre> <h3>sulogin</h3>
<p>sulogin [-t N] [TTY]</p>
<p>Single user login</p>

<pre>        -p      Start a login shell
        -t SEC  Timeout
</pre> <h3>svc</h3>
<p>svc [-udopchaitkx] SERVICE_DIR...</p>
<p>Control services monitored by runsv supervisor</p>

<pre>        -u      If service is not running, start it; restart if it stops
        -d      If service is running, send TERM+CONT signals; do not restart it
        -o      Once: if service is not running, start it; do not restart it
        -pchaitk Send STOP, CONT, HUP, ALRM, INT, TERM, KILL signal to service
        -x      Exit: runsv will exit as soon as the service is down
</pre> <h3>svok</h3>
<p>svok SERVICE_DIR</p>
<p>Check whether runsv supervisor is running. Exit code is 0 if it does, 100 if it does not, 111 (with error message) if SERVICE_DIR does not exist.</p> <h3>swapoff</h3>
<p>swapoff [-a] [DEVICE]</p>
<p>Stop swapping on DEVICE</p>

<pre>        -a      Stop swapping on all swap devices
</pre> <h3>swapon</h3>
<p>swapon [-a] [-e] [-d[POL]] [DEVICE]</p>
<p>Start swapping on DEVICE</p>

<pre>        -a      Start swapping on all swap devices
        -d[POL] Discard blocks at swapon (POL=once),
                as freed (POL=pages), or both (POL omitted)
        -e      Silently skip devices that do not exist
</pre> <h3>switch_root</h3>
<p>switch_root [-c CONSOLE_DEV] NEW_ROOT NEW_INIT [ARGS]</p>
<p>Free initramfs and switch to another root fs:</p>
<p>chroot to NEW_ROOT, delete all in /, move NEW_ROOT to /, execute NEW_INIT. PID must be 1. NEW_ROOT must be a mountpoint.</p>

<pre>        -c DEV  Reopen stdio to DEV after switch
</pre> <h3>sync</h3>
<p>sync [-df] [FILE]...</p>
<p>Write all buffered blocks (in FILEs) to disk 	-d	Avoid syncing metadata 	-f	Sync filesystems underlying FILEs</p> <h3>sysctl</h3>
<p>sysctl [-enq] { -a | -p [FILE]... | [-w] [KEY[=VALUE]]... }</p>
<p>Show/set kernel parameters</p>

<pre>        -e      Don't warn about unknown keys
        -n      Don't show key names
        -q      Quiet
        -a      Show all values
        -p      Set values from FILEs (default /etc/sysctl.conf)
        -w      Set values
</pre> <h3>syslogd</h3>
<p>syslogd [OPTIONS]</p>
<p>System logging utility</p>

<pre>        -n              Run in foreground
        -R HOST[:PORT]  Log to HOST:PORT (default PORT:514)
        -L              Log locally and via network (default is network only if -R)
        -C[size_kb]     Log to shared mem buffer (use logread to read it)
        -O FILE         Log to FILE (default: /var/log/messages, stdout if -)
        -s SIZE         Max size (KB) before rotation (default 200KB, 0=off)
        -b N            N rotated logs to keep (default 1, max 99, 0=purge)
        -l N            Log only messages more urgent than prio N (1-8)
        -S              Smaller output
        -t              Strip client-generated timestamps
        -D              Drop duplicates
        -f FILE         Use FILE as config (default:/etc/syslog.conf)
</pre> <h3>tac</h3>
<p>tac [FILE]...</p>
<p>Concatenate FILEs and print them in reverse</p> <h3>tail</h3>
<p>tail [OPTIONS] [FILE]...</p>
<p>Print last 10 lines of FILEs (or stdin) to. With more than one FILE, precede each with a filename header.</p>

<pre>        -c [+]N[bkm]    Print last N bytes
        -n N[bkm]       Print last N lines
        -n +N[bkm]      Start on Nth line and print the rest
                        (b:*512 k:*1024 m:*1024^2)
        -q              Never print headers
        -v              Always print headers
        -f              Print data as file grows
        -F              Same as -f, but keep retrying
        -s SECONDS      Wait SECONDS between reads with -f
</pre> <h3>tar</h3>
<p>tar c|x|t [-ZzJjahmvokO] [-f TARFILE] [-C DIR] [FILE]...</p>
<p>Create, extract, or list files from a tar file</p>

<pre>        c       Create
        x       Extract
        t       List
        -f FILE Name of TARFILE ('-' for stdin/out)
        -C DIR  Change to DIR before operation
        -v      Verbose
        -O      Extract to stdout
        -m      Don't restore mtime
        -o      Don't restore user:group
        -k      Don't replace existing files
        -Z      (De)compress using compress
        -z      (De)compress using gzip
        -J      (De)compress using xz
        -j      (De)compress using bzip2
        --lzma  (De)compress using lzma
        -a      (De)compress based on extension
        -h      Follow symlinks
        --overwrite             Replace existing files
        --strip-components NUM  NUM of leading components to strip
        --no-recursion          Don't descend in directories
        --numeric-owner         Use numeric user:group
        --no-same-permissions   Don't restore access permissions
        --to-command COMMAND    Pipe files to COMMAND
</pre> <h3>taskset</h3>
<p>taskset [-ap] [HEXMASK | -c LIST] { PID | PROG ARGS }</p>
<p>Set or get CPU affinity</p>

<pre>        -p      Operate on PID
        -a      Operate on all threads
        -c      Affinity is a list, not mask
</pre> <h3>tc</h3>
<p>tc OBJECT CMD [dev STRING]</p>
<p>OBJECT: qdisc|class|filter CMD: add|del|change|replace|show</p>
<p>qdisc [handle QHANDLE] [root|ingress|parent CLASSID] [[QDISC_KIND] [help|OPTIONS]] 	QDISC_KIND := [p|b]fifo|tbf|prio|red|etc. qdisc show [dev STRING] [ingress] class [classid CLASSID] [root|parent CLASSID] 	[[QDISC_KIND] [help|OPTIONS] ] class show [ dev STRING ] [root|parent CLASSID] filter [pref PRIO] [protocol PROTO] 	[root|classid CLASSID] [handle FILTERID] 	[[FILTER_TYPE] [help|OPTIONS]] filter show [dev STRING] [root|parent CLASSID]</p> <h3>tee</h3>
<p>tee [-ai] [FILE]...</p>
<p>Copy stdin to each FILE, and also to stdout</p>

<pre>        -a      Append to the given FILEs, don't overwrite
        -i      Ignore interrupt signals (SIGINT)
</pre> <h3>telnet</h3>
<p>telnet [-a] [-l USER] HOST [PORT]</p>
<p>Connect to telnet server</p>

<pre>        -a      Automatic login with $USER envvar
        -l USER Automatic login as USER
</pre> <h3>tftp</h3>
<p>tftp [OPTIONS] HOST [PORT]</p>
<p>Transfer a file from/to tftp server</p>

<pre>        -l FILE Local FILE
        -r FILE Remote FILE
        -g      Get file
        -p      Put file
        -b SIZE Transfer blocks in bytes
</pre> <h3>time</h3>
<p>time [-vpa] [-o FILE] PROG ARGS</p>
<p>Run PROG, display resource usage when it exits</p>

<pre>        -v      Verbose
        -p      POSIX output format
        -f FMT  Custom format
        -o FILE Write result to FILE
        -a      Append (else overwrite)
</pre> <h3>timeout</h3>
<p>timeout [-s SIG] [-k KILL_SECS] SECS PROG ARGS</p>
<p>Run PROG. Send SIG to it if it is not gone in SECS seconds. Default SIG: TERM.If it still exists in KILL_SECS seconds, send KILL.</p> <h3>top</h3>
<p>top [-bH] [-n COUNT] [-d SECONDS]</p>
<p>Show a view of process activity in real time. Read the status of all processes from /proc each SECONDS and show a screenful of them. Keys:</p>

<pre>        N/M/P/T: sort by pid/mem/cpu/time
        R: reverse sort
        H: toggle threads
        Q,^C: exit
Options:
        -b      Batch mode
        -n N    Exit after N iterations
        -d SEC  Delay between updates
        -H      Show threads
</pre> <h3>touch</h3>
<p>touch [-cham] [-d DATE] [-t DATE] [-r FILE] FILE...</p>
<p>Update mtime of FILEs</p>

<pre>        -c      Don't create files
        -h      Don't follow links
        -a      Change only atime
        -m      Change only mtime
        -d DT   Date/time to use
        -t DT   Date/time to use
        -r FILE Use FILE's date/time
</pre> <h3>tr</h3>
<p>tr [-cds] STRING1 [STRING2]</p>
<p>Translate, squeeze, or delete characters from stdin, writing to stdout</p>

<pre>        -c      Take complement of STRING1
        -d      Delete input characters coded STRING1
        -s      Squeeze multiple output characters of STRING2 into one character
</pre> <h3>traceroute</h3>
<p>traceroute [-46Flnrv] [-f 1ST_TTL] [-m MAXTTL] [-q PROBES] [-p PORT] 	[-t TOS] [-w WAIT_SEC] [-s SRC_IP] [-i IFACE] 	[-z PAUSE_MSEC] HOST [BYTES]</p>
<p>Trace the route to HOST</p>

<pre>        -4,-6   Force IP or IPv6 name resolution
        -F      Set don't fragment bit
        -l      Display TTL value of the returned packet
        -n      Print numeric addresses
        -r      Bypass routing tables, send directly to HOST
        -v      Verbose
        -f N    First number of hops (default 1)
        -m N    Max number of hops
        -q N    Number of probes per hop (default 3)
        -p N    Base UDP port number used in probes
                (default 33434)
        -s IP   Source address
        -i IFACE Source interface
        -t N    Type-of-service in probe packets (default 0)
        -w SEC  Wait for a response (default 3)
        -z MSEC Wait before each send
</pre> <h3>traceroute6</h3>
<p>traceroute6 [-nrv] [-f 1ST_TTL] [-m MAXTTL] [-q PROBES] [-p PORT] [-t TOS] [-w WAIT_SEC] [-s SRC_IP] [-i IFACE] 	[-z PAUSE_MSEC] HOST [BYTES]</p>
<p>Trace the route to HOST</p>

<pre>        -n      Print numeric addresses
        -r      Bypass routing tables, send directly to HOST
        -v      Verbose
        -f N    First number of hops (default 1)
        -m N    Max number of hops
        -q N    Number of probes per hop (default 3)
        -p N    Base UDP port number used in probes
                (default 33434)
        -s IP   Source address
        -i IFACE Source interface
        -t N    Type-of-service in probe packets (default 0)
        -w SEC  Wait for a response (default 3)
        -z MSEC Wait before each send
</pre> <h3>truncate</h3>
<p>truncate [-c] -s SIZE FILE...</p>
<p>Truncate FILEs to SIZE</p>

<pre>        -c      Do not create files
        -s SIZE
</pre> <h3>ts</h3>
<p>ts [-is] [STRFTIME]</p>
<p>Pipe stdin to stdout, add timestamp to each line</p>

<pre>        -s      Time since start
        -i      Time since previous line
</pre> <h3>tty</h3>
<p>tty [-s]</p>
<p>Print file name of stdin's terminal</p>

<pre>        -s      Print nothing, only return exit status
</pre> <h3>tunctl</h3>
<p>tunctl [-f DEVICE] [-t NAME | -d NAME]</p>
<p>Create or delete TUN/TAP interfaces</p>

<pre>        -f DEV  TUN device (default /dev/net/tun)
        -t NAME Create iface (default: tapN)
        -d NAME Delete iface
</pre> <h3>ubirename</h3>
<p>ubirename UBI_DEVICE OLD_VOLNAME NEW_VOLNAME [OLD2 NEW2]...</p>
<p>Rename UBI volumes on UBI_DEVICE</p> <h3>udhcpc</h3>
<p>udhcpc [-fbqRB] [-a[MSEC]] [-t N] [-T SEC] [-A SEC|-n] 	[-i IFACE] [-s PROG] [-p PIDFILE] 	[-oC] [-r IP] [-V VENDOR] [-F NAME] [-x OPT:VAL]... [-O OPT]...</p>

<pre>        -i IFACE        Interface to use (default eth0)
        -s PROG         Run PROG at DHCP events (default /etc/udhcpc/default.script)
        -p FILE         Create pidfile
        -B              Request broadcast replies
        -t N            Send up to N discover packets (default 3)
        -T SEC          Pause between packets (default 3)
        -A SEC          Wait if lease is not obtained (default 20)
        -b              Background if lease is not obtained
        -n              Exit if lease is not obtained
        -q              Exit after obtaining lease
        -R              Release IP on exit
        -f              Run in foreground
        -S              Log to syslog too
        -a[MSEC]        Validate offered address with ARP ping
        -r IP           Request this IP address
        -o              Don't request any options (unless -O is given)
        -O OPT          Request option OPT from server (cumulative)
        -x OPT:VAL      Include option OPT in sent packets (cumulative)
                        Examples of string, numeric, and hex byte opts:
                        -x hostname:bbox - option 12
                        -x lease:3600 - option 51 (lease time)
                        -x 0x3d:0100BEEFC0FFEE - option 61 (client id)
                        -x 14:'&quot;dumpfile&quot;' - option 14 (shell-quoted)
        -F NAME         Ask server to update DNS mapping for NAME
        -V VENDOR       Vendor identifier (default 'udhcp VERSION')
        -C              Don't send MAC as client identifier
Signals:
        USR1    Renew lease
        USR2    Release lease
</pre> <h3>udhcpc6</h3>
<p>udhcpc6 [-fbqR] [-t N] [-T SEC] [-A SEC|-n] [-i IFACE] [-s PROG] [-p PIDFILE] [-mldo] [-r IPv6] [-x OPT:VAL]... [-O OPT]...</p>

<pre>        -i IFACE        Interface to use (default eth0)
        -p FILE         Create pidfile
        -s PROG         Run PROG at DHCP events (default /etc/udhcpc/default6.script)
        -t N            Send up to N discover packets
        -T SEC          Pause between packets (default 3)
        -A SEC          Wait if lease is not obtained (default 20)
        -b              Background if lease is not obtained
        -n              Exit if lease is not obtained
        -q              Exit after obtaining lease
        -R              Release IP on exit
        -f              Run in foreground
        -S              Log to syslog too
        -m              Send multicast renew requests rather than unicast ones
        -l              Send 'information request' instead of 'solicit'
                        (used for servers which do not assign IPv6 addresses)
        -r IPv6         Request this address ('no' to not request any IP)
        -d              Request prefix
        -o              Don't request any options (unless -O is given)
        -O OPT          Request option OPT from server (cumulative)
        -x OPT:VAL      Include option OPT in sent packets (cumulative)
                        Examples of string, numeric, and hex byte opts:
                        -x hostname:bbox - option 12
                        -x lease:3600 - option 51 (lease time)
                        -x 0x3d:0100BEEFC0FFEE - option 61 (client id)
                        -x 14:'&quot;dumpfile&quot;' - option 14 (shell-quoted)
Signals:
        USR1    Renew lease
        USR2    Release lease
</pre> <h3>udhcpd</h3>
<p>udhcpd [-fS] [-I ADDR] [-a MSEC] [CONFFILE]</p>
<p>DHCP server</p>

<pre>        -f      Run in foreground
        -S      Log to syslog too
        -I ADDR Local address
        -a MSEC Timeout for ARP ping (default 2000)
Signals:
        USR1    Update lease file
</pre> <h3>uevent</h3>
<p>uevent [PROG ARGS]</p>
<p>uevent runs PROG for every netlink notification. PROG's environment contains data passed from the kernel. Typical usage (daemon for dynamic device node creation): 	# uevent mdev &amp; mdev -s</p> <h3>umount</h3>
<p>umount [-rlfda] [-t FSTYPE] FILESYSTEM|DIRECTORY</p>
<p>Unmount filesystems</p>

<pre>        -a      Unmount all filesystems
        -r      Remount devices read-only if mount is busy
        -l      Lazy umount (detach filesystem)
        -f      Force umount (i.e., unreachable NFS server)
        -d      Free loop device if it has been used
        -t FSTYPE[,...] Unmount only these filesystem type(s)
</pre> <h3>uname</h3>
<p>uname [-amnrspvio]</p>
<p>Print system information</p>

<pre>        -a      Print all
        -m      Machine (hardware) type
        -n      Hostname
        -r      Kernel release
        -s      Kernel name (default)
        -p      Processor type
        -v      Kernel version
        -i      Hardware platform
        -o      OS name
</pre> <h3>uncompress</h3>
<p>uncompress [-cf] [FILE]...</p>
<p>Decompress FILEs (or stdin)</p>

<pre>        -c      Write to stdout
        -f      Overwrite
</pre> <h3>unexpand</h3>
<p>unexpand [-fa][-t N] [FILE]...</p>
<p>Convert spaces to tabs, writing to stdout</p>

<pre>        -a      Convert all blanks
        -f      Convert only leading blanks
        -t N    Tabstops every N chars
</pre> <h3>uniq</h3>
<p>uniq [-cduiz] [-f,s,w N] [FILE [OUTFILE]]</p>
<p>Discard duplicate lines</p>

<pre>        -c      Prefix lines by the number of occurrences
        -d      Only print duplicate lines
        -u      Only print unique lines
        -i      Ignore case
        -z      NUL terminated output
        -f N    Skip first N fields
        -s N    Skip first N chars (after any skipped fields)
        -w N    Compare N characters in line
</pre> <h3>unix2dos</h3>
<p>unix2dos [-ud] [FILE]</p>
<p>Convert FILE in-place from Unix to DOS format. When no file is given, use stdin/stdout.</p>

<pre>        -u      dos2unix
        -d      unix2dos
</pre> <h3>unlink</h3>
<p>unlink FILE</p>
<p>Delete FILE by calling <b>unlink()</b></p> <h3>unlzma</h3>
<p>unlzma [-cfk] [FILE]...</p>
<p>Decompress FILEs (or stdin)</p>

<pre>        -c      Write to stdout
        -f      Force
        -k      Keep input files
        -t      Test integrity
</pre> <h3>unshare</h3>
<p>unshare [OPTIONS] [PROG ARGS]</p>

<pre>        -m,--mount[=FILE]       Unshare mount namespace
        -u,--uts[=FILE]         Unshare UTS namespace (hostname etc.)
        -i,--ipc[=FILE]         Unshare System V IPC namespace
        -n,--net[=FILE]         Unshare network namespace
        -p,--pid[=FILE]         Unshare PID namespace
        -U,--user[=FILE]        Unshare user namespace
        -f                      Fork before execing PROG
        -r                      Map current user to root (implies -U)
        --mount-proc[=DIR]      Mount /proc filesystem first (implies -m)
        --propagation slave|shared|private|unchanged
                                Modify mount propagation in mount namespace
        --setgroups allow|deny  Control the setgroups syscall in user namespaces
</pre> <h3>unxz</h3>
<p>unxz [-cfk] [FILE]...</p>
<p>Decompress FILEs (or stdin)</p>

<pre>        -c      Write to stdout
        -f      Force
        -k      Keep input files
        -t      Test integrity
</pre> <h3>unzip</h3>
<p>unzip [-lnojpqK] FILE[.zip] [FILE]... [-x FILE]... [-d DIR]</p>
<p>Extract FILEs from ZIP archive</p>

<pre>        -l      List contents (with -q for short form)
        -n      Never overwrite files (default: ask)
        -o      Overwrite
        -j      Do not restore paths
        -p      Write to stdout
        -t      Test
        -q      Quiet
        -K      Do not clear SUID bit
        -x FILE Exclude FILEs
        -d DIR  Extract into DIR
</pre> <h3>uptime</h3>
<p>uptime</p>
<p>Display the time since the last boot</p> <h3>usleep</h3>
<p>usleep N</p>
<p>Pause for N microseconds</p> <h3>uudecode</h3>
<p>uudecode [-o OUTFILE] [INFILE]</p>
<p>Uudecode a file Finds OUTFILE in uuencoded source unless -o is given</p> <h3>uuencode</h3>
<p>uuencode [-m] [FILE] STORED_FILENAME</p>
<p>Uuencode FILE (or stdin) to stdout</p>

<pre>        -m      Use base64 encoding per RFC1521
</pre> <h3>uuidgen</h3>
<p>uuidgen</p>
<p>Generate a random UUID</p> <h3>vconfig</h3>
<p>vconfig COMMAND [OPTIONS]</p>
<p>Create and remove virtual ethernet devices</p>

<pre>        add IFACE VLAN_ID
        rem VLAN_NAME
        set_flag IFACE 0|1 VLAN_QOS
        set_egress_map VLAN_NAME SKB_PRIO VLAN_QOS
        set_ingress_map VLAN_NAME SKB_PRIO VLAN_QOS
        set_name_type NAME_TYPE
</pre> <h3>vi</h3>
<p>vi [-c CMD] [-R] [-H] [FILE]...</p>
<p>Edit FILE</p>

<pre>        -c CMD  Initial command to run ($EXINIT and ~/.exrc also available)
        -R      Read-only
        -H      List available features
</pre> <h3>vmstat</h3>
<p>vmstat [-n] [INTERVAL [COUNT]]</p>
<p>Show virtual memory statistics</p>

<pre>        -n      Show header once
</pre> <h3>w</h3>
<p>w</p>
<p>Show who is logged on</p> <h3>watch</h3>
<p>watch [-n SEC] [-tx] PROG ARGS</p>
<p>Run PROG periodically</p>

<pre>        -n SEC  Period (default 2)
        -t      Don't print header
        -x      exec(PROG,ARGS) instead of sh -c 'PROG ARGS'
</pre> <h3>watchdog</h3>
<p>watchdog [-t N[ms]] [-T N[ms]] [-F] DEV</p>
<p>Periodically write to watchdog device DEV</p>

<pre>        -T N    Reboot after N seconds if not reset (default 60)
        -t N    Reset every N seconds (default 30)
        -F      Run in foreground
</pre>
<p>Use 500ms to specify period in milliseconds</p> <h3>wc</h3>
<p>wc [-cmlwL] [FILE]...</p>
<p>Count lines, words, and bytes for FILEs (or stdin)</p>

<pre>        -c      Count bytes
        -m      Count characters
        -l      Count newlines
        -w      Count words
        -L      Print longest line length
</pre> <h3>wget</h3>
<p>wget [-cqS] [--spider] [-O FILE] [-o LOGFILE] [--header STR] [--post-data STR | --post-file FILE] [-Y on/off] 	[--no-check-certificate] [-P DIR] [-U AGENT] [-T SEC] URL...</p>
<p>Retrieve files via HTTP or FTP</p>

<pre>        --spider        Only check URL existence: $? is 0 if exists
        --header STR    Add STR (of form 'header: value') to headers
        --post-data STR Send STR using POST method
        --post-file FILE        Send FILE using POST method
        --no-check-certificate  Don't validate the server's certificate
        -c              Continue retrieval of aborted transfer
        -q              Quiet
        -P DIR          Save to DIR (default .)
        -S              Show server response
        -T SEC          Network read timeout is SEC seconds
        -O FILE         Save to FILE ('-' for stdout)
        -o LOGFILE      Log messages to FILE
        -U STR          Use STR for User-Agent header
        -Y on/off       Use proxy
</pre> <h3>which</h3>
<p>which [-a] COMMAND...</p>
<p>Locate COMMAND</p>

<pre>        -a      Show all matches
</pre> <h3>who</h3>
<p>who [-aH]</p>
<p>Show who is logged on</p>

<pre>        -a      Show all
        -H      Print column headers
</pre> <h3>whoami</h3>
<p>whoami</p>
<p>Print the user name associated with the current effective user id</p> <h3>xargs</h3>
<p>xargs [OPTIONS] [PROG ARGS]</p>
<p>Run PROG on every item given by stdin</p>

<pre>        -0      NUL terminated input
        -a FILE Read from FILE instead of stdin
        -o      Reopen stdin as /dev/tty
        -r      Don't run command if input is empty
        -t      Print the command on stderr before execution
        -p      Ask user whether to run each command
        -E STR,-e[STR]  STR stops input processing
        -I STR  Replace STR within PROG ARGS with input line
        -n N    Pass no more than N args to PROG
        -s N    Pass command line of no more than N bytes
        -P N    Run up to N PROGs in parallel
        -x      Exit if size is exceeded
</pre> <h3>xxd</h3>
<p>xxd [-ri] [-ps] [-g N] [-c N] [-l LEN] [-s OFS] [-o OFS] [FILE]</p>
<p>Hex dump FILE (or stdin)</p>

<pre>        -g N            Bytes per group (default 2)
        -c N            Bytes per line (default:16, -ps:30, -i:12)
        -ps             Show only hex bytes (no offset/spaces)
        -i              C include file style
        -l LENGTH       Show only first LENGTH bytes
        -s OFFSET       Skip OFFSET bytes
        -o OFFSET       Add OFFSET to displayed offset
        -r              Reverse (with -p, assumes no offsets in input)
</pre> <h3>xz</h3>
<p>xz -d [-cfk] [FILE]...</p>
<p>Decompress FILEs (or stdin)</p>

<pre>        -d      Decompress
        -c      Write to stdout
        -f      Force
        -k      Keep input files
        -t      Test integrity
</pre> <h3>xzcat</h3>
<p>xzcat [FILE]...</p>
<p>Decompress to stdout</p> <h3>yes</h3>
<p>yes [STRING]</p>
<p>Repeatedly print a line with STRING, or 'y'</p> <h3>zcat</h3>
<p>zcat [FILE]...</p>
<p>Decompress to stdout</p> <h2>LIBC NSS</h2>
<p>GNU Libc (glibc) uses the Name Service Switch (NSS) to configure the behavior of the C library for the local environment, and to configure how it reads system data, such as passwords and group information. This is implemented using an /etc/nsswitch.conf configuration file, and using one or more of the /lib/libnss_* libraries. BusyBox tries to avoid using any libc calls that make use of NSS. Some applets however, such as login and su, will use libc functions that require NSS.</p>
<p>If you enable CONFIG_USE_BB_PWD_GRP, BusyBox will use internal functions to directly access the /etc/passwd, /etc/group, and /etc/shadow files without using NSS. This may allow you to run your system without the need for installing any of the NSS configuration files and libraries.</p>
<p>When used with glibc, the BusyBox 'networking' applets will similarly require that you install at least some of the glibc NSS stuff (in particular, /etc/nsswitch.conf, /lib/libnss_dns*, /lib/libnss_files*, and /lib/libresolv*).</p>
<p>Shameless Plug: As an alternative, one could use a C library such as uClibc. In addition to making your system significantly smaller, uClibc does not require the use of any NSS support files or libraries.</p> <h2>MAINTAINER</h2>
<p>Denis Vlasenko &lt;vda.linux@googlemail.com&gt;</p> <h2>AUTHORS</h2>
<p>The following people have contributed code to BusyBox whether they know it or not. If you have written code included in BusyBox, you should probably be listed here so you can obtain your bit of eternal glory. If you should be listed here, or the description of what you have done needs more detail, or is incorrect, please send in an update.</p>
<p>Emanuele Aina &lt;emanuele.aina@tiscali.it&gt;</p>

<pre>    run-parts
</pre>
<p>Erik Andersen &lt;andersen@codepoet.org&gt;</p>

<pre>    Tons of new stuff, major rewrite of most of the
    core apps, tons of new apps as noted in header files.
    Lots of tedious effort writing these boring docs that
    nobody is going to actually read.
</pre>
<p>Laurence Anderson &lt;l.d.anderson@warwick.ac.uk&gt;</p>

<pre>    rpm2cpio, unzip, get_header_cpio, read_gz interface, rpm
</pre>
<p>Jeff Angielski &lt;jeff@theptrgroup.com&gt;</p>

<pre>    ftpput, ftpget
</pre>
<p>Edward Betts &lt;edward@debian.org&gt;</p>

<pre>    expr, hostid, logname, whoami
</pre>
<p>John Beppu &lt;beppu@codepoet.org&gt;</p>

<pre>    du, nslookup, sort
</pre>
<p>Brian Candler &lt;B.Candler@pobox.com&gt;</p>

<pre>    tiny-ls(ls)
</pre>
<p>Randolph Chung &lt;tausq@debian.org&gt;</p>

<pre>    fbset, ping, hostname
</pre>
<p>Dave Cinege &lt;dcinege@psychosis.com&gt;</p>

<pre>    more(v2), makedevs, dutmp, modularization, auto links file,
    various fixes, Linux Router Project maintenance
</pre>
<p>Jordan Crouse &lt;jordan@cosmicpenguin.net&gt;</p>

<pre>    ipcalc
</pre>
<p>Magnus Damm &lt;damm@opensource.se&gt;</p>

<pre>    tftp client insmod powerpc support
</pre>
<p>Larry Doolittle &lt;ldoolitt@recycle.lbl.gov&gt;</p>

<pre>    pristine source directory compilation, lots of patches and fixes.
</pre>
<p>Glenn Engel &lt;glenne@engel.org&gt;</p>

<pre>    httpd
</pre>
<p>Gennady Feldman &lt;gfeldman@gena01.com&gt;</p>

<pre>    Sysklogd (single threaded syslogd, IPC Circular buffer support,
    logread), various fixes.
</pre>
<p>Karl M. Hegbloom &lt;karlheg@debian.org&gt;</p>

<pre>    cp_mv.c, the test suite, various fixes to utility.c, &amp;c.
</pre>
<p>Daniel Jacobowitz &lt;dan@debian.org&gt;</p>

<pre>    mktemp.c
</pre>
<p>Matt Kraai &lt;kraai@alumni.cmu.edu&gt;</p>

<pre>    documentation, bugfixes, test suite
</pre>
<p>Stephan Linz &lt;linz@li-pro.net&gt;</p>

<pre>    ipcalc, Red Hat equivalence
</pre>
<p>John Lombardo &lt;john@deltanet.com&gt;</p>

<pre>    tr
</pre>
<p>Glenn McGrath &lt;bug1@iinet.net.au&gt;</p>

<pre>    Common unarchiving code and unarchiving applets, ifupdown, ftpgetput,
    nameif, sed, patch, fold, install, uudecode.
    Various bugfixes, review and apply numerous patches.
</pre>
<p>Manuel Novoa III &lt;mjn3@codepoet.org&gt;</p>

<pre>    cat, head, mkfifo, mknod, rmdir, sleep, tee, tty, uniq, usleep, wc, yes,
    mesg, vconfig, make_directory, parse_mode, dirname, mode_string,
    get_last_path_component, simplify_path, and a number trivial libbb routines
    also bug fixes, partial rewrites, and size optimizations in
    ash, basename, cal, cmp, cp, df, du, echo, env, ln, logname, md5sum, mkdir,
    mv, realpath, rm, sort, tail, touch, uname, watch, arith, human_readable,
    interface, dutmp, ifconfig, route
</pre>
<p>Vladimir Oleynik &lt;dzo@simtreas.ru&gt;</p>

<pre>    cmdedit; xargs(current), httpd(current);
    ports: ash, crond, fdisk, inetd, stty, traceroute, top;
    locale, various fixes
    and irreconcilable critic of everything not perfect.
</pre>
<p>Bruce Perens &lt;bruce@pixar.com&gt;</p>

<pre>    Original author of BusyBox in 1995, 1996. Some of his code can
    still be found hiding here and there...
</pre>
<p>Tim Riker &lt;Tim@Rikers.org&gt;</p>

<pre>    bug fixes, member of fan club
</pre>
<p>Kent Robotti &lt;robotti@metconnect.com&gt;</p>

<pre>    reset, tons and tons of bug reports and patches.
</pre>
<p>Chip Rosenthal &lt;chip@unicom.com&gt;, &lt;crosenth@covad.com&gt;</p>

<pre>    wget - Contributed by permission of Covad Communications
</pre>
<p>Pavel Roskin &lt;proski@gnu.org&gt;</p>

<pre>    Lots of bugs fixes and patches.
</pre>
<p>Gyepi Sam &lt;gyepi@praxis-sw.com&gt;</p>

<pre>    Remote logging feature for syslogd
</pre>
<p>Linus Torvalds &lt;torvalds@transmeta.com&gt;</p>

<pre>    mkswap, fsck.minix, mkfs.minix
</pre>
<p>Mark Whitley &lt;markw@codepoet.org&gt;</p>

<pre>    grep, sed, cut, xargs(previous),
    style-guide, new-applet-HOWTO, bug fixes, etc.
</pre>
<p>Charles P. Wright &lt;cpwright@villagenet.com&gt;</p>

<pre>    gzip, mini-netcat(nc)
</pre>
<p>Enrique Zanardi &lt;ezanardi@ull.es&gt;</p>

<pre>    tarcat (since removed), loadkmap, various fixes, Debian maintenance
</pre>
<p>Tito Ragusa &lt;farmatito@tiscali.it&gt;</p>

<pre>    devfsd and size optimizations in strings, openvt and deallocvt.
</pre>
<p>Paul Fox &lt;pgf@foxharp.boston.ma.us&gt;</p>

<pre>    vi editing mode for ash, various other patches/fixes
</pre>
<p>Roberto A. Foglietta &lt;me@roberto.foglietta.name&gt;</p>

<pre>    port: dnsd
</pre>
<p>Bernhard Reutner-Fischer &lt;rep.dot.nop@gmail.com&gt;</p>

<pre>    misc
</pre>
<p>Mike Frysinger &lt;vapier@gentoo.org&gt;</p>

<pre>    initial e2fsprogs, printenv, setarch, sum, misc
</pre>
<p>Jie Zhang &lt;jie.zhang@analog.com&gt;</p>

<pre>    fixed two bugs in msh and hush (exitcode of killed processes)
</pre>

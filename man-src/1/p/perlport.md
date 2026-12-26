---

title: "perlport(1)"
name: "perlport"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlport/"
description: "perlport – Writing portable Perl"
---

<p>perlport – Writing portable Perl</p> <h2>DESCRIPTION</h2>
<p>Perl runs on numerous operating systems. While most of them share much in common, they also have their own unique features.</p>
<p>This document is meant to help you to find out what constitutes portable Perl code. That way once you make a decision to write portably, you know where the lines are drawn, and you can stay within them.</p>
<p>There is a tradeoff between taking full advantage of one particular type of computer and taking advantage of a full range of them. Naturally, as you broaden your range and become more diverse, the common factors drop, and you are left with an increasingly smaller area of common ground in which you can operate to accomplish a particular task. Thus, when you begin attacking a problem, it is important to consider under which part of the tradeoff curve you want to operate. Specifically, you must decide whether it is important that the task that you are coding has the full generality of being portable, or whether to just get the job done right now. This is the hardest choice to be made. The rest is easy, because Perl provides many choices, whichever way you want to approach your problem.</p>
<p>Looking at it another way, writing portable code is usually about willfully limiting your available choices. Naturally, it takes discipline and sacrifice to do that. The product of portability and convenience may be a constant. You have been warned.</p>
<p>Be aware of two important points:</p>
<dl> 
<dt>Not all Perl programs have to be portable</dt> 
<dd>There is no reason you should not use Perl as a language to glue Unix tools together, or to prototype a Macintosh application, or to manage the Windows registry. If it makes no sense to aim for portability for one reason or another in a given program, then don't bother.</dd> 
<dt>Nearly all of Perl already <i>is</i> portable</dt> 
<dd>Don't be fooled into thinking that it is hard to create portable Perl code. It isn't. Perl tries its level-best to bridge the gaps between what's available on different platforms, and all the means available to use those features. Thus almost all Perl code runs on any machine without modification. But there are some significant issues in writing portable code, and this document is entirely about those issues.</dd>
</dl>
<p>Here's the general rule: When you approach a task commonly done using a whole range of platforms, think about writing portable code. That way, you don't sacrifice much by way of the implementation choices you can avail yourself of, and at the same time you can give your users lots of platform choices. On the other hand, when you have to take advantage of some unique feature of a particular platform, as is often the case with systems programming (whether for Unix, Windows, VMS, etc.), consider writing platform-specific code.</p>
<p>When the code will run on only two or three operating systems, you may need to consider only the differences of those particular systems. The important thing is to decide where the code will run and to be deliberate in your decision.</p>
<p>The material below is separated into three main sections: main issues of portability (&quot;ISSUES&quot;), platform-specific issues (&quot;PLATFORMS&quot;), and built-in Perl functions that behave differently on various ports (&quot;FUNCTION IMPLEMENTATIONS&quot;).</p>
<p>This information should not be considered complete; it includes possibly transient information about idiosyncrasies of some of the ports, almost all of which are in a state of constant evolution. Thus, this material should be considered a perpetual work in progress (&quot;&lt;IMG SRC=&quot;yellow_sign.gif&quot; ALT=&quot;Under Construction&quot;&gt;&quot;).</p> <h2>ISSUES</h2> <h3>Newlines</h3>
<p>In most operating systems, lines in files are terminated by newlines. Just what is used as a newline may vary from OS to OS. Unix traditionally uses &quot;\012&quot;, one type of DOSish I/O uses &quot;\015\012&quot;, Mac OS uses &quot;\015&quot;, and z/OS uses &quot;\025&quot;.</p>
<p>Perl uses &quot;\n&quot; to represent the &quot;logical&quot; newline, where what is logical may depend on the platform in use. In MacPerl, &quot;\n&quot; always means &quot;\015&quot;. On EBCDIC platforms, &quot;\n&quot; could be &quot;\025&quot; or &quot;\045&quot;. In DOSish perls, &quot;\n&quot; usually means &quot;\012&quot;, but when accessing a file in &quot;text&quot; mode, perl uses the &quot;:crlf&quot; layer that translates it to (or from) &quot;\015\012&quot;, depending on whether you're reading or writing. Unix does the same thing on ttys in canonical mode. &quot;\015\012&quot; is commonly referred to as CRLF.</p>
<p>To trim trailing newlines from text lines use &quot;chomp&quot;. With default settings that function looks for a trailing &quot;\n&quot; character and thus trims in a portable way.</p>
<p>When dealing with binary files (or text files in binary mode) be sure to explicitly set $/ to the appropriate value for your file format before using &quot;chomp&quot;.</p>
<p>Because of the &quot;text&quot; mode translation, DOSish perls have limitations in using &quot;seek&quot; and &quot;tell&quot; on a file accessed in &quot;text&quot; mode. Stick to &quot;seek&quot;-ing to locations you got from &quot;tell&quot; (and no others), and you are usually free to use &quot;seek&quot; and &quot;tell&quot; even in &quot;text&quot; mode. Using &quot;seek&quot; or &quot;tell&quot; or other file operations may be non-portable. If you use &quot;binmode&quot; on a file, however, you can usually &quot;seek&quot; and &quot;tell&quot; with arbitrary values safely.</p>
<p>A common misconception in socket programming is that &quot;\n eq \012&quot; everywhere. When using protocols such as common Internet protocols, &quot;\012&quot; and &quot;\015&quot; are called for specifically, and the values of the logical &quot;\n&quot; and &quot;\r&quot; (carriage return) are not reliable.</p>

<pre>    print $socket &quot;Hi there, client!\r\n&quot;;      # WRONG
    print $socket &quot;Hi there, client!\015\012&quot;;  # RIGHT
</pre>
<p>However, using &quot;\015\012&quot; (or &quot;\cM\cJ&quot;, or &quot;\x0D\x0A&quot;) can be tedious and unsightly, as well as confusing to those maintaining the code. As such, the &quot;Socket&quot; module supplies the Right Thing for those who want it.</p>

<pre>    use Socket qw(:DEFAULT :crlf);
    print $socket &quot;Hi there, client!$CRLF&quot;      # RIGHT
</pre>
<p>When reading from a socket, remember that the default input record separator $/ is &quot;\n&quot;, but robust socket code will recognize as either &quot;\012&quot; or &quot;\015\012&quot; as end of line:</p>

<pre>    while (&lt;$socket&gt;) {  # NOT ADVISABLE!
        # ...
    }
</pre>
<p>Because both CRLF and LF end in LF, the input record separator can be set to LF and any CR stripped later. Better to write:</p>

<pre>    use Socket qw(:DEFAULT :crlf);
    local($/) = LF;      # not needed if $/ is already \012
    while (&lt;$socket&gt;) {
        s/$CR?$LF/\n/;   # not sure if socket uses LF or CRLF, OK
    #   s/\015?\012/\n/; # same thing
    }
</pre>
<p>This example is preferred over the previous one--even for Unix platforms--because now any &quot;\015&quot;'s (&quot;\cM&quot;'s) are stripped out (and there was much rejoicing).</p>
<p>Similarly, functions that return text data--such as a function that fetches a web page--should sometimes translate newlines before returning the data, if they've not yet been translated to the local newline representation. A single line of code will often suffice:</p>

<pre>    $data =~ s/\015?\012/\n/g;
    return $data;
</pre>
<p>Some of this may be confusing. Here's a handy reference to the ASCII CR and LF characters. You can print it out and stick it in your wallet.</p>

<pre>    LF  eq  \012  eq  \x0A  eq  \cJ  eq  chr(10)  eq  ASCII 10
    CR  eq  \015  eq  \x0D  eq  \cM  eq  chr(13)  eq  ASCII 13
             | Unix | DOS  | Mac  |
        ---------------------------
        \n   |  LF  |  LF  |  CR  |
        \r   |  CR  |  CR  |  LF  |
        \n * |  LF  | CRLF |  CR  |
        \r * |  CR  |  CR  |  LF  |
        ---------------------------
        * text-mode STDIO
</pre>
<p>The Unix column assumes that you are not accessing a serial line (like a tty) in canonical mode. If you are, then CR on input becomes &quot;\n&quot;, and &quot;\n&quot; on output becomes CRLF.</p>
<p>These are just the most common definitions of &quot;\n&quot; and &quot;\r&quot; in Perl. There may well be others. For example, on an EBCDIC implementation such as z/OS (OS/390) or OS/400 (using the ILE, the PASE is ASCII-based) the above material is similar to &quot;Unix&quot; but the code numbers change:</p>

<pre>    LF  eq  \025  eq  \x15  eq  \cU  eq  chr(21)  eq  CP-1047 21
    LF  eq  \045  eq  \x25  eq           chr(37)  eq  CP-0037 37
    CR  eq  \015  eq  \x0D  eq  \cM  eq  chr(13)  eq  CP-1047 13
    CR  eq  \015  eq  \x0D  eq  \cM  eq  chr(13)  eq  CP-0037 13
             | z/OS | OS/400 |
        ----------------------
        \n   |  LF  |  LF    |
        \r   |  CR  |  CR    |
        \n * |  LF  |  LF    |
        \r * |  CR  |  CR    |
        ----------------------
        * text-mode STDIO
</pre> <h3>Numbers endianness and Width</h3>
<p>Different CPUs store integers and floating point numbers in different orders (called <i>endianness</i>) and widths (32-bit and 64-bit being the most common today). This affects your programs when they attempt to transfer numbers in binary format from one CPU architecture to another, usually either &quot;live&quot; via network connection, or by storing the numbers to secondary storage such as a disk file or tape.</p>
<p>Conflicting storage orders make an utter mess out of the numbers. If a little-endian host (Intel, VAX) stores 0x12345678 (305419896 in decimal), a big-endian host (Motorola, Sparc, PA) reads it as 0x78563412 (2018915346 in decimal). Alpha and MIPS can be either: Digital/Compaq used/uses them in little-endian mode; SGI/Cray uses them in big-endian mode. To avoid this problem in network (socket) connections use the &quot;pack&quot; and &quot;unpack&quot; formats &quot;n&quot; and &quot;N&quot;, the &quot;network&quot; orders. These are guaranteed to be portable.</p>
<p>As of Perl 5.10.0, you can also use the &quot;&gt;&quot; and &quot;&lt;&quot; modifiers to force big- or little-endian byte-order. This is useful if you want to store signed integers or 64-bit integers, for example.</p>
<p>You can explore the endianness of your platform by unpacking a data structure packed in native format such as:</p>

<pre>    print unpack(&quot;h*&quot;, pack(&quot;s2&quot;, 1, 2)), &quot;\n&quot;;
    # '10002000' on e.g. Intel x86 or Alpha 21064 in little-endian mode
    # '00100020' on e.g. Motorola 68040
</pre>
<p>If you need to distinguish between endian architectures you could use either of the variables set like so:</p>

<pre>    $is_big_endian   = unpack(&quot;h*&quot;, pack(&quot;s&quot;, 1)) =~ /01/;
    $is_little_endian = unpack(&quot;h*&quot;, pack(&quot;s&quot;, 1)) =~ /^1/;
</pre>
<p>Differing widths can cause truncation even between platforms of equal endianness. The platform of shorter width loses the upper parts of the number. There is no good solution for this problem except to avoid transferring or storing raw binary numbers.</p>
<p>One can circumnavigate both these problems in two ways. Either transfer and store numbers always in text format, instead of raw binary, or else consider using modules like &quot;Data::Dumper&quot; and &quot;Storable&quot; (included as of Perl 5.8). Keeping all data as text significantly simplifies matters.</p> <h3>Files and Filesystems</h3>
<p>Most platforms these days structure files in a hierarchical fashion. So, it is reasonably safe to assume that all platforms support the notion of a &quot;path&quot; to uniquely identify a file on the system. How that path is really written, though, differs considerably.</p>
<p>Although similar, file path specifications differ between Unix, Windows, Mac OS, OS/2, VMS, VOS, RISC OS, and probably others. Unix, for example, is one of the few OSes that has the elegant idea of a single root directory.</p>
<p>DOS, OS/2, VMS, VOS, and Windows can work similarly to Unix with &quot;/&quot; as path separator, or in their own idiosyncratic ways (such as having several root directories and various &quot;unrooted&quot; device files such NIL: and LPT:).</p>
<p>Mac OS 9 and earlier used &quot;:&quot; as a path separator instead of &quot;/&quot;.</p>
<p>The filesystem may support neither hard links (&quot;link&quot;) nor symbolic links (&quot;symlink&quot;, &quot;readlink&quot;, &quot;lstat&quot;).</p>
<p>The filesystem may support neither access timestamp nor change timestamp (meaning that about the only portable timestamp is the modification timestamp), or one second granularity of any timestamps (e.g. the FAT filesystem limits the time granularity to two seconds).</p>
<p>The &quot;inode change timestamp&quot; (the &quot;-C&quot; filetest) may really be the &quot;creation timestamp&quot; (which it is not in Unix).</p>
<p>VOS perl can emulate Unix filenames with &quot;/&quot; as path separator. The native pathname characters greater-than, less-than, number-sign, and percent-sign are always accepted.</p>
<p>RISC OS perl can emulate Unix filenames with &quot;/&quot; as path separator, or go native and use &quot;.&quot; for path separator and &quot;:&quot; to signal filesystems and disk names.</p>
<p>Don't assume Unix filesystem access semantics: that read, write, and execute are all the permissions there are, and even if they exist, that their semantics (for example what do &quot;r&quot;, &quot;w&quot;, and &quot;x&quot; mean on a directory) are the Unix ones. The various Unix/POSIX compatibility layers usually try to make interfaces like &quot;chmod&quot; work, but sometimes there simply is no good mapping.</p>
<p>The &quot;File::Spec&quot; modules provide methods to manipulate path specifications and return the results in native format for each platform. This is often unnecessary as Unix-style paths are understood by Perl on every supported platform, but if you need to produce native paths for a native utility that does not understand Unix syntax, or if you are operating on paths or path components in unknown (and thus possibly native) syntax, &quot;File::Spec&quot; is your friend. Here are two brief examples:</p>

<pre>    use File::Spec::Functions;
    chdir(updir());        # go up one directory
    # Concatenate a path from its components
    my $file = catfile(updir(), 'temp', 'file.txt');
    # on Unix:    '../temp/file.txt'
    # on Win32:   '..\temp\file.txt'
    # on VMS:     '[-.temp]file.txt'
</pre>
<p>In general, production code should not have file paths hardcoded. Making them user-supplied or read from a configuration file is better, keeping in mind that file path syntax varies on different machines.</p>
<p>This is especially noticeable in scripts like Makefiles and test suites, which often assume &quot;/&quot; as a path separator for subdirectories.</p>
<p>Also of use is &quot;File::Basename&quot; from the standard distribution, which splits a pathname into pieces (base filename, full path to directory, and file suffix).</p>
<p>Even when on a single platform (if you can call Unix a single platform), remember not to count on the existence or the contents of particular system-specific files or directories, like <i>/etc/passwd</i>, <i>/etc/sendmail.conf</i>, <i>/etc/resolv.conf</i>, or even <i>/tmp/</i>. For example, <i>/etc/passwd</i> may exist but not contain the encrypted passwords, because the system is using some form of enhanced security. Or it may not contain all the accounts, because the system is using NIS. If code does need to rely on such a file, include a description of the file and its format in the code's documentation, then make it easy for the user to override the default location of the file.</p>
<p>Don't assume a text file will end with a newline. They should, but people forget.</p>
<p>Do not have two files or directories of the same name with different case, like <i>test.pl</i> and <i>Test.pl</i>, as many platforms have case-insensitive (or at least case-forgiving) filenames. Also, try not to have non-word characters (except for &quot;.&quot;) in the names, and keep them to the 8.3 convention, for maximum portability, onerous a burden though this may appear.</p>
<p>Likewise, when using the &quot;AutoSplit&quot; module, try to keep your functions to 8.3 naming and case-insensitive conventions; or, at the least, make it so the resulting files have a unique (case-insensitively) first 8 characters.</p>
<p>Whitespace in filenames is tolerated on most systems, but not all, and even on systems where it might be tolerated, some utilities might become confused by such whitespace.</p>
<p>Many systems (DOS, VMS ODS-2) cannot have more than one &quot;.&quot; in their filenames.</p>
<p>Don't assume &quot;&gt;&quot; won't be the first character of a filename. Always use the three-arg version of &quot;open&quot;:</p>

<pre>    open my $fh, '&lt;', $existing_file) or die $!;
</pre>
<p>Two-arg &quot;open&quot; is magic and can translate characters like &quot;&gt;&quot;, &quot;&lt;&quot;, and &quot;|&quot; in filenames, which is usually the wrong thing to do. &quot;sysopen&quot; and three-arg &quot;open&quot; don't have this problem.</p>
<p>Don't use &quot;:&quot; as a part of a filename since many systems use that for their own semantics (Mac OS Classic for separating pathname components, many networking schemes and utilities for separating the nodename and the pathname, and so on). For the same reasons, avoid &quot;@&quot;, &quot;;&quot; and &quot;|&quot;.</p>
<p>Don't assume that in pathnames you can collapse two leading slashes &quot;//&quot; into one: some networking and clustering filesystems have special semantics for that. Let the operating system sort it out.</p>
<p>The <i>portable filename characters</i> as defined by ANSI C are</p>

<pre> a b c d e f g h i j k l m n o p q r s t u v w x y z
 A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
 0 1 2 3 4 5 6 7 8 9
 . _ -
</pre>
<p>and &quot;-&quot; shouldn't be the first character. If you want to be hypercorrect, stay case-insensitive and within the 8.3 naming convention (all the files and directories have to be unique within one directory if their names are lowercased and truncated to eight characters before the &quot;.&quot;, if any, and to three characters after the &quot;.&quot;, if any). (And do not use &quot;.&quot;s in directory names.)</p>
<p>On Windows extra &quot;.&quot;s at the end of a file or directory name are ignored in most circumstances, and a directory name containing only three or more &quot;.&quot;s are treated as the current directory by some APIs.</p> <h3>System Interaction</h3>
<p>Not all platforms provide a command line. These are usually platforms that rely primarily on a Graphical User Interface (GUI) for user interaction. A program requiring a command line interface might not work everywhere. This is probably for the user of the program to deal with, so don't stay up late worrying about it.</p>
<p>Some platforms can't delete or rename files held open by the system, this limitation may also apply to changing filesystem metainformation like file permissions or owners. Remember to &quot;close&quot; files when you are done with them. Don't &quot;unlink&quot; or &quot;rename&quot; an open file. Don't &quot;tie&quot; or &quot;open&quot; a file already tied or opened; &quot;untie&quot; or &quot;close&quot; it first.</p>
<p>Don't open the same file more than once at a time for writing, as some operating systems put mandatory locks on such files.</p>
<p>Don't assume that write/modify permission on a directory gives the right to add or delete files/directories in that directory. That is filesystem specific: in some filesystems you need write/modify permission also (or even just) in the file/directory itself. In some filesystems (AFS, DFS) the permission to add/delete directory entries is a completely separate permission.</p>
<p>Don't assume that a single &quot;unlink&quot; completely gets rid of the file: some filesystems (most notably the ones in VMS) have versioned filesystems, and &quot;unlink&quot; removes only the most recent one (it doesn't remove all the versions because by default the native tools on those platforms remove just the most recent version, too). The portable idiom to remove all the versions of a file is</p>

<pre>    1 while unlink &quot;file&quot;;
</pre>
<p>This will terminate if the file is undeletable for some reason (protected, not there, and so on).</p>
<p>Don't count on a specific environment variable existing in %ENV. Don't count on %ENV entries being case-sensitive, or even case-preserving. Don't try to clear %ENV by saying &quot;%ENV = ();&quot;, or, if you really have to, make it conditional on &quot;$^O ne 'VMS'&quot; since in VMS the %ENV table is much more than a per-process key-value string table.</p>
<p>On VMS, some entries in the %ENV hash are dynamically created when their key is used on a read if they did not previously exist. The values for $ENV{HOME}, $ENV{TERM}, $ENV{PATH}, and $ENV{USER}, are known to be dynamically generated. The specific names that are dynamically generated may vary with the version of the C library on VMS, and more may exist than are documented.</p>
<p>On VMS by default, changes to the %ENV hash persist after perl exits. Subsequent invocations of perl in the same process can inadvertently inherit environment settings that were meant to be temporary.</p>
<p>Don't count on signals or %SIG for anything.</p>
<p>Don't count on filename globbing. Use &quot;opendir&quot;, &quot;readdir&quot;, and &quot;closedir&quot; instead.</p>
<p>Don't count on per-program environment variables, or per-program current directories.</p>
<p>Don't count on specific values of $!, neither numeric nor especially the string values. Users may switch their locales causing error messages to be translated into their languages. If you can trust a POSIXish environment, you can portably use the symbols defined by the &quot;Errno&quot; module, like &quot;ENOENT&quot;. And don't trust on the values of $! at all except immediately after a failed system call.</p> <h3>Command names versus file pathnames</h3>
<p>Don't assume that the name used to invoke a command or program with &quot;system&quot; or &quot;exec&quot; can also be used to test for the existence of the file that holds the executable code for that command or program. First, many systems have &quot;internal&quot; commands that are built-in to the shell or OS and while these commands can be invoked, there is no corresponding file. Second, some operating systems (e.g., Cygwin, OS/2, and VOS) have required suffixes for executable files; these suffixes are generally permitted on the command name but are not required. Thus, a command like &quot;perl&quot; might exist in a file named <i>perl</i>, <i>perl.exe</i>, or <i>perl.pm</i>, depending on the operating system. The variable $Config{_exe} in the &quot;Config&quot; module holds the executable suffix, if any. Third, the VMS port carefully sets up $^X and $Config{perlpath} so that no further processing is required. This is just as well, because the matching regular expression used below would then have to deal with a possible trailing version number in the VMS file name.</p>
<p>To convert $^X to a file pathname, taking account of the requirements of the various operating system possibilities, say:</p>

<pre> use Config;
 my $thisperl = $^X;
 if ($^O ne 'VMS') {
     $thisperl .= $Config{_exe}
         unless $thisperl =~ m/\Q$Config{_exe}\E$/i;
 }
</pre>
<p>To convert $Config{perlpath} to a file pathname, say:</p>

<pre> use Config;
 my $thisperl = $Config{perlpath};
 if ($^O ne 'VMS') {
     $thisperl .= $Config{_exe}
         unless $thisperl =~ m/\Q$Config{_exe}\E$/i;
 }
</pre> <h3>Networking</h3>
<p>Don't assume that you can reach the public Internet.</p>
<p>Don't assume that there is only one way to get through firewalls to the public Internet.</p>
<p>Don't assume that you can reach outside world through any other port than 80, or some web proxy. ftp is blocked by many firewalls.</p>
<p>Don't assume that you can send email by connecting to the local SMTP port.</p>
<p>Don't assume that you can reach yourself or any node by the name 'localhost'. The same goes for '127.0.0.1'. You will have to try both.</p>
<p>Don't assume that the host has only one network card, or that it can't bind to many virtual IP addresses.</p>
<p>Don't assume a particular network device name.</p>
<p>Don't assume a particular set of &quot;ioctl&quot;s will work.</p>
<p>Don't assume that you can ping hosts and get replies.</p>
<p>Don't assume that any particular port (service) will respond.</p>
<p>Don't assume that &quot;Sys::Hostname&quot; (or any other API or command) returns either a fully qualified hostname or a non-qualified hostname: it all depends on how the system had been configured. Also remember that for things such as DHCP and NAT, the hostname you get back might not be very useful.</p>
<p>All the above <i>don't</i>s may look daunting, and they are, but the key is to degrade gracefully if one cannot reach the particular network service one wants. Croaking or hanging do not look very professional.</p> <h3>Interprocess Communication (IPC)</h3>
<p>In general, don't directly access the system in code meant to be portable. That means, no &quot;system&quot;, &quot;exec&quot;, &quot;fork&quot;, &quot;pipe&quot;, `` or &quot;qx//&quot;, &quot;open&quot; with a &quot;|&quot;, nor any of the other things that makes being a Perl hacker worth being.</p>
<p>Commands that launch external processes are generally supported on most platforms (though many of them do not support any type of forking). The problem with using them arises from what you invoke them on. External tools are often named differently on different platforms, may not be available in the same location, might accept different arguments, can behave differently, and often present their results in a platform-dependent way. Thus, you should seldom depend on them to produce consistent results. (Then again, if you're calling &quot;netstat -a&quot;, you probably don't expect it to run on both Unix and CP/M.)</p>
<p>One especially common bit of Perl code is opening a pipe to <b>sendmail</b>:</p>

<pre>    open(my $mail, '|-', '/usr/lib/sendmail -t')
        or die &quot;cannot fork sendmail: $!&quot;;
</pre>
<p>This is fine for systems programming when sendmail is known to be available. But it is not fine for many non-Unix systems, and even some Unix systems that may not have sendmail installed. If a portable solution is needed, see the various distributions on CPAN that deal with it. &quot;Mail::Mailer&quot; and &quot;Mail::Send&quot; in the &quot;MailTools&quot; distribution are commonly used, and provide several mailing methods, including &quot;mail&quot;, &quot;sendmail&quot;, and direct SMTP (via &quot;Net::SMTP&quot;) if a mail transfer agent is not available. &quot;Mail::Sendmail&quot; is a standalone module that provides simple, platform-independent mailing.</p>
<p>The Unix System V IPC (&quot;msg*(), sem*(), shm*()&quot;) is not available even on all Unix platforms.</p>
<p>Do not use either the bare result of &quot;pack(&quot;N&quot;, 10, 20, 30, 40)&quot; or bare v-strings (such as &quot;v10.20.30.40&quot;) to represent IPv4 addresses: both forms just pack the four bytes into network order. That this would be equal to the C language &quot;in_addr&quot; struct (which is what the socket code internally uses) is not guaranteed. To be portable use the routines of the &quot;Socket&quot; module, such as &quot;inet_aton&quot;, &quot;inet_ntoa&quot;, and &quot;sockaddr_in&quot;.</p>
<p>The rule of thumb for portable code is: Do it all in portable Perl, or use a module (that may internally implement it with platform-specific code, but exposes a common interface).</p> <h3>External Subroutines (XS)</h3>
<p>XS code can usually be made to work with any platform, but dependent libraries, header files, etc., might not be readily available or portable, or the XS code itself might be platform-specific, just as Perl code might be. If the libraries and headers are portable, then it is normally reasonable to make sure the XS code is portable, too.</p>
<p>A different type of portability issue arises when writing XS code: availability of a C compiler on the end-user's system. C brings with it its own portability issues, and writing XS code will expose you to some of those. Writing purely in Perl is an easier way to achieve portability.</p> <h3>Standard Modules</h3>
<p>In general, the standard modules work across platforms. Notable exceptions are the &quot;CPAN&quot; module (which currently makes connections to external programs that may not be available), platform-specific modules (like &quot;ExtUtils::MM_VMS&quot;), and DBM modules.</p>
<p>There is no one DBM module available on all platforms. &quot;SDBM_File&quot; and the others are generally available on all Unix and DOSish ports, but not in MacPerl, where only &quot;NDBM_File&quot; and &quot;DB_File&quot; are available.</p>
<p>The good news is that at least some DBM module should be available, and &quot;AnyDBM_File&quot; will use whichever module it can find. Of course, then the code needs to be fairly strict, dropping to the greatest common factor (e.g., not exceeding 1K for each record), so that it will work with any DBM module. See AnyDBM_File for more details.</p> <h3>Time and Date</h3>
<p>The system's notion of time of day and calendar date is controlled in widely different ways. Don't assume the timezone is stored in $ENV{TZ}, and even if it is, don't assume that you can control the timezone through that variable. Don't assume anything about the three-letter timezone abbreviations (for example that MST would be the Mountain Standard Time, it's been known to stand for Moscow Standard Time). If you need to use timezones, express them in some unambiguous format like the exact number of minutes offset from UTC, or the POSIX timezone format.</p>
<p>Don't assume that the epoch starts at 00:00:00, January 1, 1970, because that is OS- and implementation-specific. It is better to store a date in an unambiguous representation. The ISO 8601 standard defines YYYY-MM-DD as the date format, or YYYY-MM-DDTHH:MM:SS (that's a literal &quot;T&quot; separating the date from the time). Please do use the ISO 8601 instead of making us guess what date 02/03/04 might be. ISO 8601 even sorts nicely as-is. A text representation (like &quot;1987-12-18&quot;) can be easily converted into an OS-specific value using a module like &quot;Time::Piece&quot; (see &quot;Date Parsing&quot; in Time::Piece) or &quot;Date::Parse&quot;. An array of values, such as those returned by &quot;localtime&quot;, can be converted to an OS-specific representation using &quot;Time::Local&quot;.</p>
<p>When calculating specific times, such as for tests in time or date modules, it may be appropriate to calculate an offset for the epoch.</p>

<pre>    use Time::Local qw(timegm);
    my $offset = timegm(0, 0, 0, 1, 0, 1970);
</pre>
<p>The value for $offset in Unix will be 0, but in Mac OS Classic will be some large number. $offset can then be added to a Unix time value to get what should be the proper value on any system.</p> <h3>Character sets and character encoding</h3>
<p>Assume very little about character sets.</p>
<p>Assume nothing about numerical values (&quot;ord&quot;, &quot;chr&quot;) of characters. Do not use explicit code point ranges (like &quot;\xHH-\xHH)&quot;. However, starting in Perl v5.22, regular expression pattern bracketed character class ranges specified like &quot;qr/[\N{U+HH}-\N{U+HH}]/&quot; are portable, and starting in Perl v5.24, the same ranges are portable in &quot;tr///&quot;. You can portably use symbolic character classes like &quot;[:print:]&quot;.</p>
<p>Do not assume that the alphabetic characters are encoded contiguously (in the numeric sense). There may be gaps. Special coding in Perl, however, guarantees that all subsets of &quot;qr/[A-Z]/&quot;, &quot;qr/[a-z]/&quot;, and &quot;qr/[0-9]/&quot; behave as expected. &quot;tr///&quot; behaves the same for these ranges. In patterns, any ranges specified with end points using the &quot;\N{...}&quot; notations ensures character set portability, but it is a bug in Perl v5.22 that this isn't true of &quot;tr///&quot;, fixed in v5.24.</p>
<p>Do not assume anything about the ordering of the characters. The lowercase letters may come before or after the uppercase letters; the lowercase and uppercase may be interlaced so that both &quot;a&quot; and &quot;A&quot; come before &quot;b&quot;; the accented and other international characters may be interlaced so that ä comes before &quot;b&quot;. Unicode::Collate can be used to sort this all out.</p> <h3>Internationalisation</h3>
<p>If you may assume POSIX (a rather large assumption), you may read more about the POSIX locale system from perllocale. The locale system at least attempts to make things a little bit more portable, or at least more convenient and native-friendly for non-English users. The system affects character sets and encoding, and date and time formatting--amongst other things.</p>
<p>If you really want to be international, you should consider Unicode. See perluniintro and perlunicode for more information.</p>
<p>By default Perl assumes your source code is written in an 8-bit ASCII superset. To embed Unicode characters in your strings and regexes, you can use the &quot;\x{HH}&quot; or (more portably) &quot;\N{U+HH}&quot; notations. You can also use the &quot;utf8&quot; pragma and write your code in UTF-8, which lets you use Unicode characters directly (not just in quoted constructs but also in identifiers).</p> <h3>System Resources</h3>
<p>If your code is destined for systems with severely constrained (or missing!) virtual memory systems then you want to be <i>especially</i> mindful of avoiding wasteful constructs such as:</p>

<pre>    my @lines = &lt;$very_large_file&gt;;            # bad
    while (&lt;$fh&gt;) {$file .= $_}                # sometimes bad
    my $file = join('', &lt;$fh&gt;);                # better
</pre>
<p>The last two constructs may appear unintuitive to most people. The first repeatedly grows a string, whereas the second allocates a large chunk of memory in one go. On some systems, the second is more efficient than the first.</p> <h3>Security</h3>
<p>Most multi-user platforms provide basic levels of security, usually implemented at the filesystem level. Some, however, unfortunately do not. Thus the notion of user id, or &quot;home&quot; directory, or even the state of being logged-in, may be unrecognizable on many platforms. If you write programs that are security-conscious, it is usually best to know what type of system you will be running under so that you can write code explicitly for that platform (or class of platforms).</p>
<p>Don't assume the Unix filesystem access semantics: the operating system or the filesystem may be using some ACL systems, which are richer languages than the usual &quot;rwx&quot;. Even if the &quot;rwx&quot; exist, their semantics might be different.</p>
<p>(From the security viewpoint, testing for permissions before attempting to do something is silly anyway: if one tries this, there is potential for race conditions. Someone or something might change the permissions between the permissions check and the actual operation. Just try the operation.)</p>
<p>Don't assume the Unix user and group semantics: especially, don't expect $&lt; and $&gt; (or $( and $)) to work for switching identities (or memberships).</p>
<p>Don't assume set-uid and set-gid semantics. (And even if you do, think twice: set-uid and set-gid are a known can of security worms.)</p> <h3>Style</h3>
<p>For those times when it is necessary to have platform-specific code, consider keeping the platform-specific code in one place, making porting to other platforms easier. Use the &quot;Config&quot; module and the special variable $^O to differentiate platforms, as described in &quot;PLATFORMS&quot;.</p>
<p>Beware of the &quot;else syndrome&quot;:</p>

<pre>  if ($^O eq 'MSWin32') {
    # code that assumes Windows
  } else {
    # code that assumes Linux
  }
</pre>
<p>The &quot;else&quot; branch should be used for the really ultimate fallback, not for code specific to some platform.</p>
<p>Be careful in the tests you supply with your module or programs. Module code may be fully portable, but its tests might not be. This often happens when tests spawn off other processes or call external programs to aid in the testing, or when (as noted above) the tests assume certain things about the filesystem and paths. Be careful not to depend on a specific output style for errors, such as when checking $! after a failed system call. Using $! for anything else than displaying it as output is doubtful (though see the &quot;Errno&quot; module for testing reasonably portably for error value). Some platforms expect a certain output format, and Perl on those platforms may have been adjusted accordingly. Most specifically, don't anchor a regex when testing an error value.</p> <h2>CPAN Testers</h2>
<p>Modules uploaded to CPAN are tested by a variety of volunteers on different platforms. These CPAN testers are notified by mail of each new upload, and reply to the list with PASS, FAIL, NA (not applicable to this platform), or UNKNOWN (unknown), along with any relevant notations.</p>
<p>The purpose of the testing is twofold: one, to help developers fix any problems in their code that crop up because of lack of testing on other platforms; two, to provide users with information about whether a given module works on a given platform.</p>
<p>Also see:</p>
<ul> <li>Mailing list: cpan-testers-discuss@perl.org</li> <li>Testing results: &lt;https://www.cpantesters.org/&gt;</li>
</ul> <h2>PLATFORMS</h2>
<p>Perl is built with a $^O variable that indicates the operating system it was built on. This was implemented to help speed up code that would otherwise have to &quot;use Config&quot; and use the value of $Config{osname}. Of course, to get more detailed information about the system, looking into %Config is certainly recommended.</p>
<p>%Config cannot always be trusted, however, because it was built at compile time. If perl was built in one place, then transferred elsewhere, some values may be wrong. The values may even have been edited after the fact.</p> <h3>Unix</h3>
<p>Perl works on a bewildering variety of Unix and Unix-like platforms (see e.g. most of the files in the <i>hints/</i> directory in the source code kit). On most of these systems, the value of $^O (hence $Config{osname}, too) is determined either by lowercasing and stripping punctuation from the first field of the string returned by typing &quot;uname -a&quot; (or a similar command) at the shell prompt or by testing the file system for the presence of uniquely named files such as a kernel or header file. Here, for example, are a few of the more popular Unix flavors:</p>

<pre>    uname         $^O        $Config{archname}
    --------------------------------------------
    AIX           aix        aix
    BSD/OS        bsdos      i386-bsdos
    Darwin        darwin     darwin
    DYNIX/ptx     dynixptx   i386-dynixptx
    FreeBSD       freebsd    freebsd-i386
    Haiku         haiku      BePC-haiku
    Linux         linux      arm-linux
    Linux         linux      armv5tel-linux
    Linux         linux      i386-linux
    Linux         linux      i586-linux
    Linux         linux      ppc-linux
    HP-UX         hpux       PA-RISC1.1
    IRIX          irix       irix
    Mac OS X      darwin     darwin
    NeXT 3        next       next-fat
    NeXT 4        next       OPENSTEP-Mach
    openbsd       openbsd    i386-openbsd
    OSF1          dec_osf    alpha-dec_osf
    reliantunix-n svr4       RM400-svr4
    SCO_SV        sco_sv     i386-sco_sv
    SINIX-N       svr4       RM400-svr4
    sn4609        unicos     CRAY_C90-unicos
    sn6521        unicosmk   t3e-unicosmk
    sn9617        unicos     CRAY_J90-unicos
    SunOS         solaris    sun4-solaris
    SunOS         solaris    i86pc-solaris
    SunOS4        sunos      sun4-sunos
</pre>
<p>Because the value of $Config{archname} may depend on the hardware architecture, it can vary more than the value of $^O.</p> <h3>DOS and Derivatives</h3>
<p>Perl has long been ported to Intel-style microcomputers running under systems like PC-DOS, MS-DOS, OS/2, and most Windows platforms you can bring yourself to mention (except for Windows CE, if you count that). Users familiar with <i>COMMAND.COM</i> or <i>CMD.EXE</i> style shells should be aware that each of these file specifications may have subtle differences:</p>

<pre>    my $filespec0 = &quot;c:/foo/bar/file.txt&quot;;
    my $filespec1 = &quot;c:\\foo\\bar\\file.txt&quot;;
    my $filespec2 = 'c:\foo\bar\file.txt';
    my $filespec3 = 'c:\\foo\\bar\\file.txt';
</pre>
<p>System calls accept either &quot;/&quot; or &quot;\&quot; as the path separator. However, many command-line utilities of DOS vintage treat &quot;/&quot; as the option prefix, so may get confused by filenames containing &quot;/&quot;. Aside from calling any external programs, &quot;/&quot; will work just fine, and probably better, as it is more consistent with popular usage, and avoids the problem of remembering what to backwhack and what not to.</p>
<p>The DOS FAT filesystem can accommodate only &quot;8.3&quot; style filenames. Under the &quot;case-insensitive, but case-preserving&quot; HPFS (OS/2) and NTFS (NT) filesystems you may have to be careful about case returned with functions like &quot;readdir&quot; or used with functions like &quot;open&quot; or &quot;opendir&quot;.</p>
<p>DOS also treats several filenames as special, such as <i>AUX</i>, <i>PRN</i>, <i>NUL</i>, <i>CON</i>, <i>COM1</i>, <i>LPT1</i>, <i>LPT2</i>, etc. Unfortunately, sometimes these filenames won't even work if you include an explicit directory prefix. It is best to avoid such filenames, if you want your code to be portable to DOS and its derivatives. It's hard to know what these all are, unfortunately.</p>
<p>Users of these operating systems may also wish to make use of scripts such as <i>pl2bat.bat</i> to put wrappers around your scripts.</p>
<p>Newline (&quot;\n&quot;) is translated as &quot;\015\012&quot; by the I/O system when reading from and writing to files (see &quot;Newlines&quot;). binmode($filehandle) will keep &quot;\n&quot; translated as &quot;\012&quot; for that filehandle. &quot;binmode&quot; should always be used for code that deals with binary data. That's assuming you realize in advance that your data is in binary. General-purpose programs should often assume nothing about their data.</p>
<p>The $^O variable and the $Config{archname} values for various DOSish perls are as follows:</p>

<pre>    OS             $^O       $Config{archname}  ID    Version
    ---------------------------------------------------------
    MS-DOS         dos       ?
    PC-DOS         dos       ?
    OS/2           os2       ?
    Windows 3.1    ?         ?                  0     3 01
    Windows 95     MSWin32   MSWin32-x86        1     4 00
    Windows 98     MSWin32   MSWin32-x86        1     4 10
    Windows ME     MSWin32   MSWin32-x86        1     ?
    Windows NT     MSWin32   MSWin32-x86        2     4 xx
    Windows NT     MSWin32   MSWin32-ALPHA      2     4 xx
    Windows NT     MSWin32   MSWin32-ppc        2     4 xx
    Windows 2000   MSWin32   MSWin32-x86        2     5 00
    Windows XP     MSWin32   MSWin32-x86        2     5 01
    Windows 2003   MSWin32   MSWin32-x86        2     5 02
    Windows Vista  MSWin32   MSWin32-x86        2     6 00
    Windows 7      MSWin32   MSWin32-x86        2     6 01
    Windows 7      MSWin32   MSWin32-x64        2     6 01
    Windows 2008   MSWin32   MSWin32-x86        2     6 01
    Windows 2008   MSWin32   MSWin32-x64        2     6 01
    Windows CE     MSWin32   ?                  3
    Cygwin         cygwin    cygwin
</pre>
<p>The various MSWin32 Perl's can distinguish the OS they are running on via the value of the fifth element of the list returned from Win32::GetOSVersion(). For example:</p>

<pre>    if ($^O eq 'MSWin32') {
        my @os_version_info = Win32::GetOSVersion();
        print +('3.1','95','NT')[$os_version_info[4]],&quot;\n&quot;;
    }
</pre>
<p>There are also &quot;Win32::IsWinNT()|Win32/Win32::IsWinNT()&quot;, &quot;Win32::IsWin95()|Win32/Win32::IsWin95()&quot;, and Win32::GetOSName(); try &quot;perldoc Win32&quot;. The very portable POSIX::uname() will work too:</p>

<pre>    c:\&gt; perl -MPOSIX -we &quot;print join '|', uname&quot;
    Windows NT|moonru|5.0|Build 2195 (Service Pack 2)|x86
</pre>
<p>Errors set by Winsock functions are now put directly into $^E, and the relevant &quot;WSAE*&quot; error codes are now exported from the Errno and POSIX modules for testing this against.</p>
<p>The previous behavior of putting the errors (converted to POSIX-style &quot;E*&quot; error codes since Perl 5.20.0) into $! was buggy due to the non-equivalence of like-named Winsock and POSIX error constants, a relationship between which has unfortunately been established in one way or another since Perl 5.8.0.</p>
<p>The new behavior provides a much more robust solution for checking Winsock errors in portable software without accidentally matching POSIX tests that were intended for other OSes and may have different meanings for Winsock.</p>
<p>The old behavior is currently retained, warts and all, for backwards compatibility, but users are encouraged to change any code that tests $! against &quot;E*&quot; constants for Winsock errors to instead test $^E against &quot;WSAE*&quot; constants. After a suitable deprecation period, which started with Perl 5.24, the old behavior may be removed, leaving $! unchanged after Winsock function calls, to avoid any possible confusion over which error variable to check.</p>
<p>Also see:</p>
<ul> <li>The EMX environment for DOS, OS/2, etc. emx@iaehv.nl, &lt;ftp://hobbes.nmsu.edu/pub/os2/dev/emx/&gt; Also perlos2.</li> <li>Build instructions for Win32 in perlwin32, or under the Cygnus environment in perlcygwin.</li> <li>The &quot;Win32::*&quot; modules in Win32.</li> <li>The ActiveState Pages, &lt;https://www.activestate.com/&gt;</li> <li>The Cygwin environment for Win32; <i>README.cygwin</i> (installed as perlcygwin), &lt;https://www.cygwin.com/&gt;</li> <li>Build instructions for OS/2, perlos2</li>
</ul> <h3>VMS</h3>
<p>Perl on VMS is discussed in perlvms in the Perl distribution.</p>
<p>The official name of VMS as of this writing is OpenVMS.</p>
<p>Interacting with Perl from the Digital Command Language (DCL) shell often requires a different set of quotation marks than Unix shells do. For example:</p>

<pre>    $ perl -e &quot;print &quot;&quot;Hello, world.\n&quot;&quot;&quot;
    Hello, world.
</pre>
<p>There are several ways to wrap your Perl scripts in DCL <i>.COM</i> files, if you are so inclined. For example:</p>

<pre>    $ write sys$output &quot;Hello from DCL!&quot;
    $ if p1 .eqs. &quot;&quot;
    $ then perl -x 'f$environment(&quot;PROCEDURE&quot;)
    $ else perl -x - 'p1 'p2 'p3 'p4 'p5 'p6 'p7 'p8
    $ deck/dollars=&quot;__END__&quot;
    #!/usr/bin/perl
    print &quot;Hello from Perl!\n&quot;;
    __END__
    $ endif
</pre>
<p>Do take care with &quot;$ ASSIGN/nolog/user SYS$COMMAND: SYS$INPUT&quot; if your Perl-in-DCL script expects to do things like &quot;$read = &lt;STDIN&gt;;&quot;.</p>
<p>The VMS operating system has two filesystems, designated by their on-disk structure (ODS) level: ODS-2 and its successor ODS-5. The initial port of Perl to VMS pre-dates ODS-5, but all current testing and development assumes ODS-5 and its capabilities, including case preservation, extended characters in filespecs, and names up to 8192 bytes long.</p>
<p>Perl on VMS can accept either VMS- or Unix-style file specifications as in either of the following:</p>

<pre>    $ perl -ne &quot;print if /perl_setup/i&quot; SYS$LOGIN:LOGIN.COM
    $ perl -ne &quot;print if /perl_setup/i&quot; /sys$login/login.com
</pre>
<p>but not a mixture of both as in:</p>

<pre>    $ perl -ne &quot;print if /perl_setup/i&quot; sys$login:/login.com
    Can't open sys$login:/login.com: file specification syntax error
</pre>
<p>In general, the easiest path to portability is always to specify filenames in Unix format unless they will need to be processed by native commands or utilities. Because of this latter consideration, the File::Spec module by default returns native format specifications regardless of input format. This default may be reversed so that filenames are always reported in Unix format by specifying the &quot;DECC$FILENAME_UNIX_REPORT&quot; feature logical in the environment.</p>
<p>The file type, or extension, is always present in a VMS-format file specification even if it's zero-length. This means that, by default, &quot;readdir&quot; will return a trailing dot on a file with no extension, so where you would see &quot;a&quot; on Unix you'll see &quot;a.&quot; on VMS. However, the trailing dot may be suppressed by enabling the &quot;DECC$READDIR_DROPDOTNOTYPE&quot; feature in the environment (see the CRTL documentation on feature logical names).</p>
<p>What &quot;\n&quot; represents depends on the type of file opened. It usually represents &quot;\012&quot; but it could also be &quot;\015&quot;, &quot;\012&quot;, &quot;\015\012&quot;, &quot;\000&quot;, &quot;\040&quot;, or nothing depending on the file organization and record format. The &quot;VMS::Stdio&quot; module provides access to the special fopen() requirements of files with unusual attributes on VMS.</p>
<p>The value of $^O on OpenVMS is &quot;VMS&quot;. To determine the architecture that you are running on refer to $Config{archname}.</p>
<p>On VMS, perl determines the UTC offset from the &quot;SYS$TIMEZONE_DIFFERENTIAL&quot; logical name. Although the VMS epoch began at 17-NOV-1858 00:00:00.00, calls to &quot;localtime&quot; are adjusted to count offsets from 01-JAN-1970 00:00:00.00, just like Unix.</p>
<p>Also see:</p>
<ul> <li><i>README.vms</i> (installed as <i>README_vms</i>), perlvms</li> <li>vmsperl list, vmsperl-subscribe@perl.org</li> <li>vmsperl on the web, &lt;http://www.sidhe.org/vmsperl/index.html&gt;</li> <li>VMS Software Inc. web site, &lt;http://www.vmssoftware.com&gt;</li>
</ul> <h3>VOS</h3>
<p>Perl on VOS (also known as OpenVOS) is discussed in <i>README.vos</i> in the Perl distribution (installed as perlvos). Perl on VOS can accept either VOS- or Unix-style file specifications as in either of the following:</p>

<pre>    $ perl -ne &quot;print if /perl_setup/i&quot; &gt;system&gt;notices
    $ perl -ne &quot;print if /perl_setup/i&quot; /system/notices
</pre>
<p>or even a mixture of both as in:</p>

<pre>    $ perl -ne &quot;print if /perl_setup/i&quot; &gt;system/notices
</pre>
<p>Even though VOS allows the slash character to appear in object names, because the VOS port of Perl interprets it as a pathname delimiting character, VOS files, directories, or links whose names contain a slash character cannot be processed. Such files must be renamed before they can be processed by Perl.</p>
<p>Older releases of VOS (prior to OpenVOS Release 17.0) limit file names to 32 or fewer characters, prohibit file names from starting with a &quot;-&quot; character, and prohibit file names from containing &quot; &quot; (space) or any character from the set &quot;!#%&amp;'()*;&lt;=&gt;?&quot;.</p>
<p>Newer releases of VOS (OpenVOS Release 17.0 or later) support a feature known as extended names. On these releases, file names can contain up to 255 characters, are prohibited from starting with a &quot;-&quot; character, and the set of prohibited characters is reduced to &quot;#%*&lt;&gt;?&quot;. There are restrictions involving spaces and apostrophes: these characters must not begin or end a name, nor can they immediately precede or follow a period. Additionally, a space must not immediately precede another space or hyphen. Specifically, the following character combinations are prohibited: space-space, space-hyphen, period-space, space-period, period-apostrophe, apostrophe-period, leading or trailing space, and leading or trailing apostrophe. Although an extended file name is limited to 255 characters, a path name is still limited to 256 characters.</p>
<p>The value of $^O on VOS is &quot;vos&quot;. To determine the architecture that you are running on refer to $Config{archname}.</p>
<p>Also see:</p>
<ul> <li><i>README.vos</i> (installed as perlvos)</li> <li>The VOS mailing list. <p>There is no specific mailing list for Perl on VOS. You can contact the Stratus Technologies Customer Assistance Center (CAC) for your region, or you can use the contact information located in the distribution files on the Stratus Anonymous FTP site.</p> </li> <li>Stratus Technologies on the web at &lt;http://www.stratus.com&gt;</li> <li>VOS Open-Source Software on the web at &lt;http://ftp.stratus.com/pub/vos/vos.html&gt;</li>
</ul> <h3>EBCDIC Platforms</h3>
<p>v5.22 core Perl runs on z/OS (formerly OS/390). Theoretically it could run on the successors of OS/400 on AS/400 minicomputers as well as VM/ESA, and BS2000 for S/390 Mainframes. Such computers use EBCDIC character sets internally (usually Character Code Set ID 0037 for OS/400 and either 1047 or POSIX-BC for S/390 systems).</p>
<p>The rest of this section may need updating, but we don't know what it should say. Please submit comments to &lt;https://github.com/Perl/perl5/issues&gt;.</p>
<p>On the mainframe Perl currently works under the &quot;Unix system services for OS/390&quot; (formerly known as OpenEdition), VM/ESA OpenEdition, or the BS200 POSIX-BC system (BS2000 is supported in Perl 5.6 and greater). See perlos390 for details. Note that for OS/400 there is also a port of Perl 5.8.1/5.10.0 or later to the PASE which is ASCII-based (as opposed to ILE which is EBCDIC-based), see perlos400.</p>
<p>As of R2.5 of USS for OS/390 and Version 2.3 of VM/ESA these Unix sub-systems do not support the &quot;#!&quot; shebang trick for script invocation. Hence, on OS/390 and VM/ESA Perl scripts can be executed with a header similar to the following simple script:</p>

<pre>    : # use perl
        eval 'exec /usr/local/bin/perl -S $0 ${1+&quot;$@&quot;}'
            if 0;
    #!/usr/local/bin/perl     # just a comment really
    print &quot;Hello from perl!\n&quot;;
</pre>
<p>OS/390 will support the &quot;#!&quot; shebang trick in release 2.8 and beyond. Calls to &quot;system&quot; and backticks can use POSIX shell syntax on all S/390 systems.</p>
<p>On the AS/400, if PERL5 is in your library list, you may need to wrap your Perl scripts in a CL procedure to invoke them like so:</p>

<pre>    BEGIN
      CALL PGM(PERL5/PERL) PARM('/QOpenSys/hello.pl')
    ENDPGM
</pre>
<p>This will invoke the Perl script <i>hello.pl</i> in the root of the QOpenSys file system. On the AS/400 calls to &quot;system&quot; or backticks must use CL syntax.</p>
<p>On these platforms, bear in mind that the EBCDIC character set may have an effect on what happens with some Perl functions (such as &quot;chr&quot;, &quot;pack&quot;, &quot;print&quot;, &quot;printf&quot;, &quot;ord&quot;, &quot;sort&quot;, &quot;sprintf&quot;, &quot;unpack&quot;), as well as bit-fiddling with ASCII constants using operators like &quot;^&quot;, &quot;&amp;&quot; and &quot;|&quot;, not to mention dealing with socket interfaces to ASCII computers (see &quot;Newlines&quot;).</p>
<p>Fortunately, most web servers for the mainframe will correctly translate the &quot;\n&quot; in the following statement to its ASCII equivalent (&quot;\r&quot; is the same under both Unix and z/OS):</p>

<pre>    print &quot;Content-type: text/html\r\n\r\n&quot;;
</pre>
<p>The values of $^O on some of these platforms include:</p>

<pre>    uname         $^O        $Config{archname}
    --------------------------------------------
    OS/390        os390      os390
    OS400         os400      os400
    POSIX-BC      posix-bc   BS2000-posix-bc
</pre>
<p>Some simple tricks for determining if you are running on an EBCDIC platform could include any of the following (perhaps all):</p>

<pre>    if (&quot;\t&quot; eq &quot;\005&quot;)  { print &quot;EBCDIC may be spoken here!\n&quot;; }
    if (ord('A') == 193) { print &quot;EBCDIC may be spoken here!\n&quot;; }
    if (chr(169) eq 'z') { print &quot;EBCDIC may be spoken here!\n&quot;; }
</pre>
<p>One thing you may not want to rely on is the EBCDIC encoding of punctuation characters since these may differ from code page to code page (and once your module or script is rumoured to work with EBCDIC, folks will want it to work with all EBCDIC character sets).</p>
<p>Also see:</p>
<ul> <li>perlos390, perlos400, perlbs2000, perlebcdic.</li> <li>The perl-mvs@perl.org list is for discussion of porting issues as well as general usage issues for all EBCDIC Perls. Send a message body of &quot;subscribe perl-mvs&quot; to majordomo@perl.org.</li> <li>AS/400 Perl information at &lt;http://as400.rochester.ibm.com/&gt; as well as on CPAN in the <i>ports/</i> directory.</li>
</ul> <h3>Acorn RISC OS</h3>
<p>Because Acorns use ASCII with newlines (&quot;\n&quot;) in text files as &quot;\012&quot; like Unix, and because Unix filename emulation is turned on by default, most simple scripts will probably work &quot;out of the box&quot;. The native filesystem is modular, and individual filesystems are free to be case-sensitive or insensitive, and are usually case-preserving. Some native filesystems have name length limits, which file and directory names are silently truncated to fit. Scripts should be aware that the standard filesystem currently has a name length limit of <b>10</b> characters, with up to 77 items in a directory, but other filesystems may not impose such limitations.</p>
<p>Native filenames are of the form</p>

<pre>    Filesystem#Special_Field::DiskName.$.Directory.Directory.File
</pre>
<p>where</p>

<pre>    Special_Field is not usually present, but may contain . and $ .
    Filesystem =~ m|[A-Za-z0-9_]|
    DsicName   =~ m|[A-Za-z0-9_/]|
    $ represents the root directory
    . is the path separator
    @ is the current directory (per filesystem but machine global)
    ^ is the parent directory
    Directory and File =~ m|[^\0- &quot;\.\$\%\&amp;:\@\\^\|\177]+|
</pre>
<p>The default filename translation is roughly &quot;tr|/.|./|&quot;, swapping dots and slashes.</p>
<p>Note that &quot;&quot;ADFS::HardDisk.$.File&quot; ne 'ADFS::HardDisk.$.File'&quot; and that the second stage of &quot;$&quot; interpolation in regular expressions will fall foul of the $. variable if scripts are not careful.</p>
<p>Logical paths specified by system variables containing comma-separated search lists are also allowed; hence &quot;System:Modules&quot; is a valid filename, and the filesystem will prefix &quot;Modules&quot; with each section of &quot;System$Path&quot; until a name is made that points to an object on disk. Writing to a new file &quot;System:Modules&quot; would be allowed only if &quot;System$Path&quot; contains a single item list. The filesystem will also expand system variables in filenames if enclosed in angle brackets, so &quot;&lt;System$Dir&gt;.Modules&quot; would look for the file &quot;$ENV{'System$Dir'} . 'Modules'&quot;. The obvious implication of this is that <b>fully qualified filenames can start with </b><b>&quot;&lt;&gt;&quot;</b> and the three-argument form of &quot;open&quot; should always be used.</p>
<p>Because &quot;.&quot; was in use as a directory separator and filenames could not be assumed to be unique after 10 characters, Acorn implemented the C compiler to strip the trailing &quot;.c&quot; &quot;.h&quot; &quot;.s&quot; and &quot;.o&quot; suffix from filenames specified in source code and store the respective files in subdirectories named after the suffix. Hence files are translated:</p>

<pre>    foo.h           h.foo
    C:foo.h         C:h.foo        (logical path variable)
    sys/os.h        sys.h.os       (C compiler groks Unix-speak)
    10charname.c    c.10charname
    10charname.o    o.10charname
    11charname_.c   c.11charname   (assuming filesystem truncates at 10)
</pre>
<p>The Unix emulation library's translation of filenames to native assumes that this sort of translation is required, and it allows a user-defined list of known suffixes that it will transpose in this fashion. This may seem transparent, but consider that with these rules <i>foo/bar/baz.h</i> and <i>foo/bar/h/baz</i> both map to <i>foo.bar.h.baz</i>, and that &quot;readdir&quot; and &quot;glob&quot; cannot and do not attempt to emulate the reverse mapping. Other &quot;.&quot;'s in filenames are translated to &quot;/&quot;.</p>
<p>As implied above, the environment accessed through %ENV is global, and the convention is that program specific environment variables are of the form &quot;Program$Name&quot;. Each filesystem maintains a current directory, and the current filesystem's current directory is the <b>global</b> current directory. Consequently, sociable programs don't change the current directory but rely on full pathnames, and programs (and Makefiles) cannot assume that they can spawn a child process which can change the current directory without affecting its parent (and everyone else for that matter).</p>
<p>Because native operating system filehandles are global and are currently allocated down from 255, with 0 being a reserved value, the Unix emulation library emulates Unix filehandles. Consequently, you can't rely on passing &quot;STDIN&quot;, &quot;STDOUT&quot;, or &quot;STDERR&quot; to your children.</p>
<p>The desire of users to express filenames of the form &quot;&lt;Foo$Dir&gt;.Bar&quot; on the command line unquoted causes problems, too: `` command output capture has to perform a guessing game. It assumes that a string &quot;&lt;[^&lt;&gt;]+\$[^&lt;&gt;]&gt;&quot; is a reference to an environment variable, whereas anything else involving &quot;&lt;&quot; or &quot;&gt;&quot; is redirection, and generally manages to be 99% right. Of course, the problem remains that scripts cannot rely on any Unix tools being available, or that any tools found have Unix-like command line arguments.</p>
<p>Extensions and XS are, in theory, buildable by anyone using free tools. In practice, many don't, as users of the Acorn platform are used to binary distributions. MakeMaker does run, but no available make currently copes with MakeMaker's makefiles; even if and when this should be fixed, the lack of a Unix-like shell will cause problems with makefile rules, especially lines of the form &quot;cd sdbm &amp;&amp; make all&quot;, and anything using quoting.</p>
<p>&quot;RISC OS&quot; is the proper name for the operating system, but the value in $^O is &quot;riscos&quot; (because we don't like shouting).</p> <h3>Other perls</h3>
<p>Perl has been ported to many platforms that do not fit into any of the categories listed above. Some, such as AmigaOS, QNX, Plan 9, and VOS, have been well-integrated into the standard Perl source code kit. You may need to see the <i>ports/</i> directory on CPAN for information, and possibly binaries, for the likes of: aos, Atari ST, lynxos, riscos, Novell Netware, Tandem Guardian, <i>etc.</i> (Yes, we know that some of these OSes may fall under the Unix category, but we are not a standards body.)</p>
<p>Some approximate operating system names and their $^O values in the &quot;OTHER&quot; category include:</p>

<pre>    OS            $^O        $Config{archname}
    ------------------------------------------
    Amiga DOS     amigaos    m68k-amigos
</pre>
<p>See also:</p>
<ul> <li>Amiga, <i>README.amiga</i> (installed as perlamiga).</li> <li>Plan 9, <i>README.plan9</i></li>
</ul> <h2>FUNCTION IMPLEMENTATIONS</h2>
<p>Listed below are functions that are either completely unimplemented or else have been implemented differently on various platforms. Preceding each description will be, in parentheses, a list of platforms that the description applies to.</p>
<p>The list may well be incomplete, or even wrong in some places. When in doubt, consult the platform-specific README files in the Perl source distribution, and any other documentation resources accompanying a given port.</p>
<p>Be aware, moreover, that even among Unix-ish systems there are variations.</p>
<p>For many functions, you can also query %Config, exported by default from the &quot;Config&quot; module. For example, to check whether the platform has the &quot;lstat&quot; call, check $Config{d_lstat}. See Config for a full description of available variables.</p> <h3>Alphabetical Listing of Perl Functions</h3>
<dl> 
<dt>-X</dt> 
<dd>(Win32) &quot;-w&quot; only inspects the read-only file attribute (FILE_ATTRIBUTE_READONLY), which determines whether the directory can be deleted, not whether it can be written to. Directories always have read and write access unless denied by discretionary access control lists (DACLs). <p>(VMS) &quot;-r&quot;, &quot;-w&quot;, &quot;-x&quot;, and &quot;-o&quot; tell whether the file is accessible, which may not reflect UIC-based file protections.</p> <p>(RISC OS) &quot;-s&quot; by name on an open file will return the space reserved on disk, rather than the current extent. &quot;-s&quot; on an open filehandle returns the current size.</p> <p>(Win32, VMS, RISC OS) &quot;-R&quot;, &quot;-W&quot;, &quot;-X&quot;, &quot;-O&quot; are indistinguishable from &quot;-r&quot;, &quot;-w&quot;, &quot;-x&quot;, &quot;-o&quot;.</p> <p>(Win32, VMS, RISC OS) &quot;-g&quot;, &quot;-k&quot;, &quot;-u&quot;, &quot;-A&quot; are not particularly meaningful.</p> <p>(VMS, RISC OS) &quot;-l&quot; is not particularly meaningful.</p> <p>(Win32) &quot;-l&quot; returns true for both symlinks and directory junctions.</p> <p>(VMS, RISC OS) &quot;-p&quot; is not particularly meaningful.</p> <p>(VMS) &quot;-d&quot; is true if passed a device spec without an explicit directory.</p> <p>(Win32) &quot;-x&quot; (or &quot;-X&quot;) determine if a file ends in one of the executable suffixes.</p> <p>(RISC OS) &quot;-x&quot; (or &quot;-X&quot;) determine if a file has an executable file type.</p> </dd> 
<dt>alarm</dt> 
<dd>(Win32) Emulated using timers that must be explicitly polled whenever Perl wants to dispatch &quot;safe signals&quot; and therefore cannot interrupt blocking system calls.</dd> 
<dt>atan2</dt> 
<dd>(Tru64, HP-UX 10.20) Due to issues with various CPUs, math libraries, compilers, and standards, results for &quot;atan2&quot; may vary depending on any combination of the above. Perl attempts to conform to the Open Group/IEEE standards for the results returned from &quot;atan2&quot;, but cannot force the issue if the system Perl is run on does not allow it. <p>The current version of the standards for &quot;atan2&quot; is available at &lt;http://www.opengroup.org/onlinepubs/009695399/functions/atan2.html&gt;.</p> </dd> 
<dt>binmode</dt> 
<dd>(RISC OS) Meaningless. <p>(VMS) Reopens file and restores pointer; if function fails, underlying filehandle may be closed, or pointer may be in a different position.</p> <p>(Win32) The value returned by &quot;tell&quot; may be affected after the call, and the filehandle may be flushed.</p> </dd> 
<dt>chdir</dt> 
<dd>(Win32) The current directory reported by the system may include any symbolic links specified to <b>chdir()</b>.</dd> 
<dt>chmod</dt> 
<dd>(Win32) Only good for changing &quot;owner&quot; read-write access; &quot;group&quot; and &quot;other&quot; bits are meaningless. <p>(RISC OS) Only good for changing &quot;owner&quot; and &quot;other&quot; read-write access.</p> <p>(VOS) Access permissions are mapped onto VOS access-control list changes.</p> <p>(Cygwin) The actual permissions set depend on the value of the &quot;CYGWIN&quot; variable in the SYSTEM environment settings.</p> <p>(Android) Setting the exec bit on some locations (generally <i>/sdcard</i>) will return true but not actually set the bit.</p> <p>(VMS) A mode argument of zero sets permissions to the user's default permission mask rather than disabling all permissions.</p> </dd> 
<dt>chown</dt> 
<dd>(Plan 9, RISC OS) Not implemented. <p>(Win32) Does nothing, but won't fail.</p> <p>(VOS) A little funky, because VOS's notion of ownership is a little funky.</p> </dd> 
<dt>chroot</dt> 
<dd>(Win32, VMS, Plan 9, RISC OS, VOS) Not implemented.</dd> 
<dt>crypt</dt> 
<dd>(Win32) May not be available if library or source was not provided when building perl. <p>(Android) Not implemented.</p> </dd> 
<dt>dbmclose</dt> 
<dd>(VMS, Plan 9, VOS) Not implemented.</dd> 
<dt>dbmopen</dt> 
<dd>(VMS, Plan 9, VOS) Not implemented.</dd> 
<dt>dump</dt> 
<dd>(RISC OS) Not useful. <p>(Cygwin, Win32) Not supported.</p> <p>(VMS) Invokes VMS debugger.</p> </dd> 
<dt>exec</dt> 
<dd>(Win32) &quot;exec LIST&quot; without the use of indirect object syntax (&quot;exec PROGRAM LIST&quot;) may fall back to trying the shell if the first spawn() fails. <p>Note that the list form of <b>exec()</b> is emulated since the Win32 API <b>CreateProcess()</b> accepts a simple string rather than an array of command-line arguments. This may have security implications for your code.</p> <p>(SunOS, Solaris, HP-UX) Does not automatically flush output handles on some platforms.</p> </dd> 
<dt>exit</dt> 
<dd>(VMS) Emulates Unix &quot;exit&quot; (which considers &quot;exit 1&quot; to indicate an error) by mapping the 1 to &quot;SS$_ABORT&quot; (44). This behavior may be overridden with the pragma &quot;use vmsish 'exit'&quot;. As with the CRTL's exit() function, &quot;exit 0&quot; is also mapped to an exit status of &quot;SS$_NORMAL&quot; (1); this mapping cannot be overridden. Any other argument to &quot;exit&quot; is used directly as Perl's exit status. On VMS, unless the future POSIX_EXIT mode is enabled, the exit code should always be a valid VMS exit code and not a generic number. When the POSIX_EXIT mode is enabled, a generic number will be encoded in a method compatible with the C library _POSIX_EXIT macro so that it can be decoded by other programs, particularly ones written in C, like the GNV package. <p>(Solaris) &quot;exit&quot; resets file pointers, which is a problem when called from a child process (created by &quot;fork&quot;) in &quot;BEGIN&quot;. A workaround is to use &quot;POSIX::_exit&quot;.</p>  <pre>    exit unless $Config{archname} =~ /\bsolaris\b/;
    require POSIX;
    POSIX::_exit(0);
    </pre> </dd> 
<dt>fcntl</dt> 
<dd>(Win32) Not implemented. <p>(VMS) Some functions available based on the version of VMS.</p> </dd> 
<dt>flock</dt> 
<dd>(VMS, RISC OS, VOS) Not implemented.</dd> 
<dt>fork</dt> 
<dd>(AmigaOS, RISC OS, VMS) Not implemented. <p>(Win32) Emulated using multiple interpreters. See perlfork.</p> <p>(SunOS, Solaris, HP-UX) Does not automatically flush output handles on some platforms.</p> </dd> 
<dt>getlogin</dt> 
<dd>(RISC OS) Not implemented.</dd> 
<dt>getpgrp</dt> 
<dd>(Win32, VMS, RISC OS) Not implemented.</dd> 
<dt>getppid</dt> 
<dd>(Win32, RISC OS) Not implemented.</dd> 
<dt>getpriority</dt> 
<dd>(Win32, VMS, RISC OS, VOS) Not implemented.</dd> 
<dt>getpwnam</dt> 
<dd>(Win32) Not implemented. <p>(RISC OS) Not useful.</p> </dd> 
<dt>getgrnam</dt> 
<dd>(Win32, VMS, RISC OS) Not implemented.</dd> 
<dt>getnetbyname</dt> 
<dd>(Android, Win32, Plan 9) Not implemented.</dd> 
<dt>getpwuid</dt> 
<dd>(Win32) Not implemented. <p>(RISC OS) Not useful.</p> </dd> 
<dt>getgrgid</dt> 
<dd>(Win32, VMS, RISC OS) Not implemented.</dd> 
<dt>getnetbyaddr</dt> 
<dd>(Android, Win32, Plan 9) Not implemented.</dd> 
<dt>getprotobynumber</dt> 
<dd>(Android) Not implemented.</dd> 
<dt>getpwent</dt> 
<dd>(Android, Win32) Not implemented.</dd> 
<dt>getgrent</dt> 
<dd>(Android, Win32, VMS) Not implemented.</dd> 
<dt>gethostbyname</dt> 
<dd>(Irix 5) gethostbyname('localhost') does not work everywhere: you may have to use gethostbyname('127.0.0.1').</dd> 
<dt>gethostent</dt> 
<dd>(Win32) Not implemented.</dd> 
<dt>getnetent</dt> 
<dd>(Android, Win32, Plan 9) Not implemented.</dd> 
<dt>getprotoent</dt> 
<dd>(Android, Win32, Plan 9) Not implemented.</dd> 
<dt>getservent</dt> 
<dd>(Win32, Plan 9) Not implemented.</dd> 
<dt>seekdir</dt> 
<dd>(Android) Not implemented.</dd> 
<dt>sethostent</dt> 
<dd>(Android, Win32, Plan 9, RISC OS) Not implemented.</dd> 
<dt>setnetent</dt> 
<dd>(Win32, Plan 9, RISC OS) Not implemented.</dd> 
<dt>setprotoent</dt> 
<dd>(Android, Win32, Plan 9, RISC OS) Not implemented.</dd> 
<dt>setservent</dt> 
<dd>(Plan 9, Win32, RISC OS) Not implemented.</dd> 
<dt>endpwent</dt> 
<dd>(Win32) Not implemented. <p>(Android) Either not implemented or a no-op.</p> </dd> 
<dt>endgrent</dt> 
<dd>(Android, RISC OS, VMS, Win32) Not implemented.</dd> 
<dt>endhostent</dt> 
<dd>(Android, Win32) Not implemented.</dd> 
<dt>endnetent</dt> 
<dd>(Android, Win32, Plan 9) Not implemented.</dd> 
<dt>endprotoent</dt> 
<dd>(Android, Win32, Plan 9) Not implemented.</dd> 
<dt>endservent</dt> 
<dd>(Plan 9, Win32) Not implemented.</dd> 
<dt>getsockopt</dt> 
<dd>(Plan 9) Not implemented.</dd> 
<dt>glob</dt> 
<dd>This operator is implemented via the &quot;File::Glob&quot; extension on most platforms. See File::Glob for portability information.</dd> 
<dt>gmtime</dt> 
<dd>In theory, &quot;gmtime&quot; is reliable from -2**63 to 2**63-1. However, because work-arounds in the implementation use floating point numbers, it will become inaccurate as the time gets larger. This is a bug and will be fixed in the future. <p>(VOS) Time values are 32-bit quantities.</p> </dd> 
<dt>ioctl</dt> 
<dd>(VMS) Not implemented. <p>(Win32) Available only for socket handles, and it does what the ioctlsocket() call in the Winsock API does.</p> <p>(RISC OS) Available only for socket handles.</p> </dd> 
<dt>kill</dt> 
<dd>(RISC OS) Not implemented, hence not useful for taint checking. <p>(Win32) &quot;kill&quot; doesn't send a signal to the identified process like it does on Unix platforms. Instead &quot;kill($sig, $pid)&quot; terminates the process identified by $pid, and makes it exit immediately with exit status $sig. As in Unix, if $sig is 0 and the specified process exists, it returns true without actually terminating it.</p> <p>(Win32) &quot;kill(-9, $pid)&quot; will terminate the process specified by $pid and recursively all child processes owned by it. This is different from the Unix semantics, where the signal will be delivered to all processes in the same process group as the process specified by $pid.</p> <p>(VMS) A pid of -1 indicating all processes on the system is not currently supported.</p> </dd> 
<dt>link</dt> 
<dd>(RISC OS, VOS) Not implemented. <p>(AmigaOS) Link count not updated because hard links are not quite that hard (They are sort of half-way between hard and soft links).</p> <p>(Win32) Hard links are implemented on Win32 under NTFS only. They are natively supported on Windows 2000 and later. On Windows NT they are implemented using the Windows POSIX subsystem support and the Perl process will need Administrator or Backup Operator privileges to create hard links.</p> <p>(VMS) Available on 64 bit OpenVMS 8.2 and later.</p> </dd> 
<dt>localtime</dt> 
<dd>&quot;localtime&quot; has the same range as &quot;gmtime&quot;, but because time zone rules change, its accuracy for historical and future times may degrade but usually by no more than an hour.</dd> 
<dt>lstat</dt> 
<dd>(RISC OS) Not implemented. <p>(Win32) Treats directory junctions as symlinks.</p> </dd> 
<dt>msgctl</dt> 
 
<dt>msgget</dt> 
 
<dt>msgsnd</dt> 
 
<dt>msgrcv</dt> 
<dd>(Android, Win32, VMS, Plan 9, RISC OS, VOS) Not implemented.</dd> 
<dt>open</dt> 
<dd>(RISC OS) Open modes &quot;|-&quot; and &quot;-|&quot; are unsupported. <p>(SunOS, Solaris, HP-UX) Opening a process does not automatically flush output handles on some platforms.</p> <p>(Win32) Both of modes &quot;|-&quot; and &quot;-|&quot; are supported, but the list form is emulated since the Win32 API <b>CreateProcess()</b> accepts a simple string rather than an array of arguments. This may have security implications for your code.</p> </dd> 
<dt>readlink</dt> 
<dd>(VMS, RISC OS) Not implemented. <p>(Win32) <b>readlink()</b> on a directory junction returns the object name, not a simple path.</p> </dd> 
<dt>rename</dt> 
<dd>(Win32) Can't move directories between directories on different logical volumes.</dd> 
<dt>rewinddir</dt> 
<dd>(Win32) Will not cause &quot;readdir&quot; to re-read the directory stream. The entries already read before the &quot;rewinddir&quot; call will just be returned again from a cache buffer.</dd> 
<dt>select</dt> 
<dd>(Win32, VMS) Only implemented on sockets. <p>(RISC OS) Only reliable on sockets.</p> <p>Note that the &quot;select FILEHANDLE&quot; form is generally portable.</p> </dd> 
<dt>semctl</dt> 
 
<dt>semget</dt> 
 
<dt>semop</dt> 
<dd>(Android, Win32, VMS, RISC OS) Not implemented.</dd> 
<dt>setgrent</dt> 
<dd>(Android, VMS, Win32, RISC OS) Not implemented.</dd> 
<dt>setpgrp</dt> 
<dd>(Win32, VMS, RISC OS, VOS) Not implemented.</dd> 
<dt>setpriority</dt> 
<dd>(Win32, VMS, RISC OS, VOS) Not implemented.</dd> 
<dt>setpwent</dt> 
<dd>(Android, Win32, RISC OS) Not implemented.</dd> 
<dt>setsockopt</dt> 
<dd>(Plan 9) Not implemented.</dd> 
<dt>shmctl</dt> 
 
<dt>shmget</dt> 
 
<dt>shmread</dt> 
 
<dt>shmwrite</dt> 
<dd>(Android, Win32, VMS, RISC OS) Not implemented.</dd> 
<dt>sleep</dt> 
<dd>(Win32) Emulated using synchronization functions such that it can be interrupted by &quot;alarm&quot;, and limited to a maximum of 4294967 seconds, approximately 49 days.</dd> 
<dt>socketpair</dt> 
<dd>(RISC OS) Not implemented. <p>(VMS) Available on 64 bit OpenVMS 8.2 and later.</p> </dd> 
<dt>stat</dt> 
<dd>Platforms that do not have &quot;rdev&quot;, &quot;blksize&quot;, or &quot;blocks&quot; will return these as '', so numeric comparison or manipulation of these fields may cause 'not numeric' warnings. <p>(Mac OS X) &quot;ctime&quot; not supported on UFS.</p> <p>(Win32) &quot;ctime&quot; is creation time instead of inode change time.</p> <p>(VMS) &quot;dev&quot; and &quot;ino&quot; are not necessarily reliable.</p> <p>(RISC OS) &quot;mtime&quot;, &quot;atime&quot; and &quot;ctime&quot; all return the last modification time. &quot;dev&quot; and &quot;ino&quot; are not necessarily reliable.</p> <p>(OS/2) &quot;dev&quot;, &quot;rdev&quot;, &quot;blksize&quot;, and &quot;blocks&quot; are not available. &quot;ino&quot; is not meaningful and will differ between stat calls on the same file.</p> <p>(Cygwin) Some versions of cygwin when doing a stat(&quot;foo&quot;) and not finding it may then attempt to stat(&quot;foo.exe&quot;).</p> </dd> 
<dt>symlink</dt> 
<dd>(RISC OS) Not implemented. <p>(Win32) Requires either elevated permissions or developer mode and a sufficiently recent version of Windows 10. You can check whether the current process has the required privileges using the <b>Win32::IsSymlinkCreationAllowed()</b> function.</p> <p>Since Windows needs to know whether the target is a directory or not when creating the link the target Perl will only create the link as a directory link when the target exists and is a directory.</p> <p>Windows does not recognize forward slashes as path separators in symbolic links. Hence on Windows, any &quot;/&quot; in the <i>OLDFILE</i> parameter to <b>symlink()</b> are converted to &quot;\&quot;. This is reflected in the result returned by <b>readlink()</b>, the &quot;\&quot; in the result are not converted back to &quot;/&quot;.</p> <p>(VMS) Implemented on 64 bit VMS 8.3. VMS requires the symbolic link to be in Unix syntax if it is intended to resolve to a valid path.</p> </dd> 
<dt>syscall</dt> 
<dd>(Win32, VMS, RISC OS, VOS) Not implemented.</dd> 
<dt>sysopen</dt> 
<dd>(Mac OS, OS/390) The traditional 0, 1, and 2 MODEs are implemented with different numeric values on some systems. The flags exported by &quot;Fcntl&quot; (&quot;O_RDONLY&quot;, &quot;O_WRONLY&quot;, &quot;O_RDWR&quot;) should work everywhere though.</dd> 
<dt>system</dt> 
<dd>(Win32) As an optimization, may not call the command shell specified in $ENV{PERL5SHELL}. &quot;system(1, @args)&quot; spawns an external process and immediately returns its process designator, without waiting for it to terminate. Return value may be used subsequently in &quot;wait&quot; or &quot;waitpid&quot;. Failure to spawn() a subprocess is indicated by setting $? to &quot;255 &lt;&lt; 8&quot;. $? is set in a way compatible with Unix (i.e. the exit status of the subprocess is obtained by &quot;$? &gt;&gt; 8&quot;, as described in the documentation). <p>Note that the list form of <b>system()</b> is emulated since the Win32 API <b>CreateProcess()</b> accepts a simple string rather than an array of command-line arguments. This may have security implications for your code.</p> <p>(RISC OS) There is no shell to process metacharacters, and the native standard is to pass a command line terminated by &quot;\n&quot; &quot;\r&quot; or &quot;\0&quot; to the spawned program. Redirection such as &quot;&gt; foo&quot; is performed (if at all) by the run time library of the spawned program. &quot;system LIST&quot; will call the Unix emulation library's &quot;exec&quot; emulation, which attempts to provide emulation of the stdin, stdout, stderr in force in the parent, provided the child program uses a compatible version of the emulation library. &quot;system SCALAR&quot; will call the native command line directly and no such emulation of a child Unix program will occur. Mileage <b>will</b> vary.</p> <p>(Win32) &quot;system LIST&quot; without the use of indirect object syntax (&quot;system PROGRAM LIST&quot;) may fall back to trying the shell if the first spawn() fails.</p> <p>(SunOS, Solaris, HP-UX) Does not automatically flush output handles on some platforms.</p> <p>(VMS) As with Win32, &quot;system(1, @args)&quot; spawns an external process and immediately returns its process designator without waiting for the process to terminate. In this case the return value may be used subsequently in &quot;wait&quot; or &quot;waitpid&quot;. Otherwise the return value is POSIX-like (shifted up by 8 bits), which only allows room for a made-up value derived from the severity bits of the native 32-bit condition code (unless overridden by &quot;use vmsish 'status'&quot;). If the native condition code is one that has a POSIX value encoded, the POSIX value will be decoded to extract the expected exit value. For more details see &quot;$?&quot; in perlvms.</p> </dd> 
<dt>telldir</dt> 
<dd>(Android) Not implemented.</dd> 
<dt>times</dt> 
<dd>(Win32) &quot;Cumulative&quot; times will be bogus. On anything other than Windows NT or Windows 2000, &quot;system&quot; time will be bogus, and &quot;user&quot; time is actually the time returned by the clock() function in the C runtime library. <p>(RISC OS) Not useful.</p> </dd> 
<dt>truncate</dt> 
<dd>(Older versions of VMS) Not implemented. <p>(VOS) Truncation to same-or-shorter lengths only.</p> <p>(Win32) If a FILEHANDLE is supplied, it must be writable and opened in append mode (i.e., use &quot;open(my $fh, '&gt;&gt;', 'filename')&quot; or &quot;sysopen(my $fh, ..., O_APPEND|O_RDWR)&quot;. If a filename is supplied, it should not be held open elsewhere.</p> </dd> 
<dt>umask</dt> 
<dd>Returns &quot;undef&quot; where unavailable. <p>(AmigaOS) &quot;umask&quot; works but the correct permissions are set only when the file is finally closed.</p> </dd> 
<dt>utime</dt> 
<dd>(VMS, RISC OS) Only the modification time is updated. <p>(Win32) May not behave as expected. Behavior depends on the C runtime library's implementation of utime(), and the filesystem being used. The FAT filesystem typically does not support an &quot;access time&quot; field, and it may limit timestamps to a granularity of two seconds.</p> </dd> 
<dt>wait</dt> 
 
<dt>waitpid</dt> 
<dd>(Win32) Can only be applied to process handles returned for processes spawned using &quot;system(1, ...)&quot; or pseudo processes created with &quot;fork&quot;. <p>(RISC OS) Not useful.</p> </dd>
</dl> <h2>Supported Platforms</h2>
<p>The following platforms are known to build Perl 5.12 (as of April 2010, its release date) from the standard source code distribution available at &lt;http://www.cpan.org/src&gt;</p>
<dl> 
<dt>Linux (x86, ARM, IA64)</dt> 
 
<dt>HP-UX</dt> 
 
<dt>AIX</dt> 
 
<dt>Win32</dt> 

</dl> <dl> 
<dt>Windows 2000</dt> 
 
<dt>Windows XP</dt> 
 
<dt>Windows Server 2003</dt> 
 
<dt>Windows Vista</dt> 
 
<dt>Windows Server 2008</dt> 
 
<dt>Windows 7</dt> 

</dl> 
<dl> 
<dt>Cygwin</dt> 
<dd>Some tests are known to fail:</dd>
</dl> <ul> <li><i>ext/XS-APItest/t/call_checker.t</i> - see &lt;https://github.com/Perl/perl5/issues/10750&gt;</li> <li><i>dist/I18N-Collate/t/I18N-Collate.t</i></li> <li><i>ext/Win32CORE/t/win32core.t</i> - may fail on recent cygwin installs.</li>
</ul> 
<dl> 
<dt>Solaris (x86, SPARC)</dt> 
 
<dt>OpenVMS</dt> 

</dl> <dl> 
<dt>Alpha (7.2 and later)</dt> 
 
<dt>I64 (8.2 and later)</dt> 

</dl> 
<dl> 
<dt>NetBSD</dt> 
 
<dt>FreeBSD</dt> 
 
<dt>Debian GNU/kFreeBSD</dt> 
 
<dt>Haiku</dt> 
 
<dt>Irix (6.5. What else?)</dt> 
 
<dt>OpenBSD</dt> 
 
<dt>Dragonfly BSD</dt> 
 
<dt>Midnight BSD</dt> 
 
<dt>QNX Neutrino RTOS (6.5.0)</dt> 
 
<dt>MirOS BSD</dt> 
 
<dt>Stratus OpenVOS (17.0 or later)</dt> 
<dd>Caveats:</dd>
</dl> <dl> 
<dt>time_t issues that may or may not be fixed</dt> 

</dl> 
<dl> 
<dt>Stratus VOS / OpenVOS</dt> 
 
<dt>AIX</dt> 
 
<dt>Android</dt> 
 
<dt>FreeMINT</dt> 
<dd>Perl now builds with FreeMiNT/Atari. It fails a few tests, that needs some investigation. <p>The FreeMiNT port uses GNU dld for loadable module capabilities. So ensure you have that library installed when building perl.</p> </dd>
</dl> <h2>EOL Platforms</h2> <h3>(Perl 5.37.1)</h3>
<p>The following platforms were supported by a previous version of Perl but have been officially removed from Perl's source code as of 5.37.1:</p>
<dl> 
<dt>Ultrix</dt> 

</dl> <h3>(Perl 5.36)</h3>
<p>The following platforms were supported by a previous version of Perl but have been officially removed from Perl's source code as of 5.36:</p>
<dl> 
<dt>NetWare</dt> 
 
<dt>DOS/DJGPP</dt> 
 
<dt>AT&amp;T UWIN</dt> 

</dl> <h3>(Perl 5.20)</h3>
<p>The following platforms were supported by a previous version of Perl but have been officially removed from Perl's source code as of 5.20:</p>
<dl> 
<dt>AT&amp;T 3b1</dt> 

</dl> <h3>(Perl 5.14)</h3>
<p>The following platforms were supported up to 5.10. They may still have worked in 5.12, but supporting code has been removed for 5.14:</p>
<dl> 
<dt>Windows 95</dt> 
 
<dt>Windows 98</dt> 
 
<dt>Windows ME</dt> 
 
<dt>Windows NT4</dt> 

</dl> <h3>(Perl 5.12)</h3>
<p>The following platforms were supported by a previous version of Perl but have been officially removed from Perl's source code as of 5.12:</p>
<dl> 
<dt>Atari MiNT</dt> 
 
<dt>Apollo Domain/OS</dt> 
 
<dt>Apple Mac OS 8/9</dt> 
 
<dt>Tenon Machten</dt> 

</dl> <h2>Supported Platforms (Perl 5.8)</h2>
<p>As of July 2002 (the Perl release 5.8.0), the following platforms were able to build Perl from the standard source code distribution available at &lt;http://www.cpan.org/src/&gt;</p>

<pre>        AIX
        BeOS
        BSD/OS          (BSDi)
        Cygwin
        DG/UX
        DOS DJGPP       1)
        DYNIX/ptx
        EPOC R5
        FreeBSD
        HI-UXMPP        (Hitachi) (5.8.0 worked but we didn't know it)
        HP-UX
        IRIX
        Linux
        Mac OS Classic
        Mac OS X        (Darwin)
        MPE/iX
        NetBSD
        NetWare
        NonStop-UX
        ReliantUNIX     (formerly SINIX)
        OpenBSD
        OpenVMS         (formerly VMS)
        Open UNIX       (Unixware) (since Perl 5.8.1/5.9.0)
        OS/2
        OS/400          (using the PASE) (since Perl 5.8.1/5.9.0)
        POSIX-BC        (formerly BS2000)
        QNX
        Solaris
        SunOS 4
        SUPER-UX        (NEC)
        Tru64 UNIX      (formerly DEC OSF/1, Digital UNIX)
        UNICOS
        UNICOS/mk
        UTS
        VOS / OpenVOS
        Win95/98/ME/2K/XP 2)
        WinCE
        z/OS            (formerly OS/390)
        VM/ESA
        1) in DOS mode either the DOS or OS/2 ports can be used
        2) compilers: Borland, MinGW (GCC), VC6
</pre>
<p>The following platforms worked with the previous releases (5.6 and 5.7), but we did not manage either to fix or to test these in time for the 5.8.0 release. There is a very good chance that many of these will work fine with the 5.8.0.</p>

<pre>        BSD/OS
        DomainOS
        Hurd
        LynxOS
        MachTen
        PowerMAX
        SCO SV
        SVR4
        Unixware
        Windows 3.1
</pre>
<p>Known to be broken for 5.8.0 (but 5.6.1 and 5.7.2 can be used):</p>

<pre>        AmigaOS 3
</pre>
<p>The following platforms have been known to build Perl from source in the past (5.005_03 and earlier), but we haven't been able to verify their status for the current release, either because the hardware/software platforms are rare or because we don't have an active champion on these platforms--or both. They used to work, though, so go ahead and try compiling them, and let &lt;https://github.com/Perl/perl5/issues&gt; know of any trouble.</p>

<pre>        3b1
        A/UX
        ConvexOS
        CX/UX
        DC/OSx
        DDE SMES
        DOS EMX
        Dynix
        EP/IX
        ESIX
        FPS
        GENIX
        Greenhills
        ISC
        MachTen 68k
        MPC
        NEWS-OS
        NextSTEP
        OpenSTEP
        Opus
        Plan 9
        RISC/os
        SCO ODT/OSR
        Stellar
        SVR2
        TI1500
        TitanOS
        Unisys Dynix
</pre>
<p>The following platforms have their own source code distributions and binaries available via &lt;http://www.cpan.org/ports/&gt;</p>

<pre>                                Perl release
        OS/400 (ILE)            5.005_02
        Tandem Guardian         5.004
</pre>
<p>The following platforms have only binaries available via &lt;http://www.cpan.org/ports/index.html&gt; :</p>

<pre>                                Perl release
        Acorn RISCOS            5.005_02
        AOS                     5.002
        LynxOS                  5.004_02
</pre>
<p>Although we do suggest that you always build your own Perl from the source code, both for maximal configurability and for security, in case you are in a hurry you can check &lt;http://www.cpan.org/ports/index.html&gt; for binary distributions.</p> <h2>SEE ALSO</h2>
<p>perlaix, perlamiga, perlbs2000, perlcygwin, perlebcdic, perlfreebsd, perlhurd, perlhpux, perlirix, perlmacosx, perlos2, perlos390, perlos400, perlplan9, perlqnx, perlsolaris, perltru64, perlunicode, perlvms, perlvos, perlwin32, and Win32.</p> <h2>AUTHORS / CONTRIBUTORS</h2>
<p>Abigail &lt;abigail@abigail.be&gt;, Charles Bailey &lt;bailey@newman.upenn.edu&gt;, Graham Barr &lt;gbarr@pobox.com&gt;, Tom Christiansen &lt;tchrist@perl.com&gt;, Nicholas Clark &lt;nick@ccl4.org&gt;, Thomas Dorner &lt;Thomas.Dorner@start.de&gt;, Andy Dougherty &lt;doughera@lafayette.edu&gt;, Dominic Dunlop &lt;domo@computer.org&gt;, Neale Ferguson &lt;neale@vma.tabnsw.com.au&gt;, David J. Fiander &lt;davidf@mks.com&gt;, Paul Green &lt;Paul.Green@stratus.com&gt;, M.J.T. Guy &lt;mjtg@cam.ac.uk&gt;, Jarkko Hietaniemi &lt;jhi@iki.fi&gt;, Luther Huffman &lt;lutherh@stratcom.com&gt;, Nick Ing-Simmons &lt;nick@ing-simmons.net&gt;, Andreas J. König &lt;a.koenig@mind.de&gt;, Markus Laker &lt;mlaker@contax.co.uk&gt;, Andrew M. Langmead &lt;aml@world.std.com&gt;, Lukas Mai &lt;l.mai@web.de&gt;, Larry Moore &lt;ljmoore@freespace.net&gt;, Paul Moore &lt;Paul.Moore@uk.origin-it.com&gt;, Chris Nandor &lt;pudge@pobox.com&gt;, Matthias Neeracher &lt;neeracher@mac.com&gt;, Philip Newton &lt;pne@cpan.org&gt;, Gary Ng &lt;71564.1743@CompuServe.COM&gt;, Tom Phoenix &lt;rootbeer@teleport.com&gt;, André Pirard &lt;A.Pirard@ulg.ac.be&gt;, Peter Prymmer &lt;pvhp@forte.com&gt;, Hugo van der Sanden &lt;hv@crypt0.demon.co.uk&gt;, Gurusamy Sarathy &lt;gsar@activestate.com&gt;, Paul J. Schinder &lt;schinder@pobox.com&gt;, Michael G Schwern &lt;schwern@pobox.com&gt;, Dan Sugalski &lt;dan@sidhe.org&gt;, Nathan Torkington &lt;gnat@frii.com&gt;, John Malmberg &lt;wb8tyw@qsl.net&gt;</p>

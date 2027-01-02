---
title: "explain(1)"
name: "explain"
section: "1"
letter: "e"
url: "/docs/linux/man/1-explain/"
description: "explain – explain system call error messages"
---

<p>explain – explain system call error messages</p> <h2>SYNOPSIS</h2>
<p>explain [ option ... ] function [ argument ... ]</p><p>explain --version</p><h2>DESCRIPTION</h2>
<p>The explain command is used to decode an error return read from an <i><a href="/docs/linux/man/1-strace/">strace</a></i>(1) listing, or silimar. Because this is being deciphered in a different process than the original, the results will be less accurate than if the program itself were to use <i>libexplain</i>(3).</p> <h3>Functions</h3>
<p>The functions understood include:</p>
<dl> 
<dt>accept <i>fildes</i> <i>addr</i> <i>addrlen</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-accept/">accept</a></i>(2) system call.</dd> 
<dt>accept4 <i>fildes</i> [[ <i>sock_addr</i> <i>sock_addr_size</i> ] <i>flags</i> ]</dt> 
<dd>The <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) system call.</dd> 
<dt>access <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-access/">access</a></i>(2) system call.</dd> 
<dt>acct <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-acct/">acct</a></i>(2) system call.</dd> 
<dt>acl_from_text <i>text</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-acl_from_text/">acl_from_text</a></i>(3) system call.</dd> 
<dt>acl_get_fd <i>fildes</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-acl_get_fd/">acl_get_fd</a></i>(3) system call.</dd> 
<dt>acl_get_file <i>pathname</i> <i>type</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a></i>(3) system call.</dd> 
<dt>acl_set_fd <i>fildes</i> <i>acl</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3) system call.</dd> 
<dt>acl_set_file <i>pathname</i> <i>type</i> <i>acl</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-acl_set_file/">acl_set_file</a></i>(3) system call.</dd> 
<dt>acl_to_text <i>acl</i> <i>len_p</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-acl_to_text/">acl_to_text</a></i>(3) system call.</dd> 
<dt>adjtime <i>delta</i> <i>olddelta</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) system call.</dd> 
<dt>adjtimex <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></i>(2) system call.</dd> 
<dt>asprintf</dt> 
<dd>The <i><a href="/docs/linux/man/3-asprintf/">asprintf</a></i>(3) system call.</dd> 
<dt>bind <i>fildes</i> <i>addr</i> <i>sockaddr_size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-bind/">bind</a></i>(2) system call.</dd> 
<dt>calloc <i>nmemb</i> <i>size</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-calloc/">calloc</a></i>(3) system call.</dd> 
<dt>chdir <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-chdir/">chdir</a></i>(2) system call.</dd> 
<dt>chmod <i>pathname</i> <i>permission‐mode</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-chmod/">chmod</a></i>(2) system call.</dd> 
<dt>chown <i>pathname</i> <i>owner</i> <i>group</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-chown/">chown</a></i>(2) system call.</dd> 
<dt>chroot <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-chroot/">chroot</a></i>(2) system call.</dd> 
<dt>close <i>fildes</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-close/">close</a></i>(2) system call.</dd> 
<dt>closedir <i>dir</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-closedir/">closedir</a></i>(3) system call.</dd> 
<dt>connect <i>fildes</i> <i>serv_addr</i> <i>serv_addr_size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-connect/">connect</a></i>(2) system call.</dd> 
<dt>creat <i>pathname</i> [ <i>permission‐mode</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-creat/">creat</a></i>(2) system call.</dd> 
<dt>dirfd <i>dir</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-dirfd/">dirfd</a></i>(3) system call.</dd> 
<dt>dup <i>fildes</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-dup/">dup</a></i>(2) system call.</dd> 
<dt>dup2 <i>oldfd</i> <i>newfd</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-dup2/">dup2</a></i>(2) system call.</dd> 
<dt>endgrent</dt> 
<dd>The <i><a href="/docs/linux/man/3-endgrent/">endgrent</a></i>(3) system call.</dd> 
<dt>eventfd <i>initval</i> <i>flags</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-eventfd/">eventfd</a></i>(2) system call.</dd> 
<dt>execlp <i>pathname</i> <i>arg</i>...</dt> 
<dd>The <i><a href="/docs/linux/man/3-execlp/">execlp</a></i>(3) system call.</dd> 
<dt>execv <i>pathname</i> <i>argv</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-execv/">execv</a></i>(3) system call.</dd> 
<dt>execve <i>pathname</i> <i>arg</i>...</dt> 
<dd>The <i><a href="/docs/linux/man/2-execve/">execve</a></i>(2) system call.</dd> 
<dt>execvp <i>pathname</i> <i>arg</i>...</dt> 
<dd>The <i><a href="/docs/linux/man/3-execvp/">execvp</a></i>(3) system call.</dd> 
<dt>fchdir <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-fchdir/">fchdir</a></i>(2) system call.</dd> 
<dt>fchmod <i>fildes</i> <i>mode</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-fchmod/">fchmod</a></i>(2) system call.</dd> 
<dt>fchown <i>fildes</i> <i>owner</i> <i>group</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-fchown/">fchown</a></i>(2) system call.</dd> 
<dt>fchownat <i>dirfd</i> <i>pathname</i> <i>owner</i> <i>group</i> <i>flags</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) system call.</dd> 
<dt>fclose <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fclose/">fclose</a></i>(3) system call.</dd> 
<dt>fcntl <i>fildes</i> <i>command</i> [ <i>arg</i> ]</dt> 
<dd>The <i><a href="/docs/linux/man/2-fcntl/">fcntl</a></i>(2) system call.</dd> 
<dt>fdopen <i>fd</i> <i>mode</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd> 
<dt>fdopendir <i>fildes</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fdopendir/">fdopendir</a></i>(3) system call.</dd> 
<dt>feof <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-feof/">feof</a></i>(3) system call.</dd> 
<dt>ferror <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-ferror/">ferror</a></i>(3) system call.</dd> 
<dt>fflush <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fflush/">fflush</a></i>(3) system call.</dd> 
<dt>fgetc <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fgetc/">fgetc</a></i>(3) system call.</dd> 
<dt>fgetpos <i>fp</i> <i>pos</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fgetpos/">fgetpos</a></i>(3) system call.</dd> 
<dt>fgets <i>data</i> <i>data_size</i> <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fgets/">fgets</a></i>(3) system call.</dd> 
<dt>fileno <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fileno/">fileno</a></i>(3) system call.</dd> 
<dt>flock <i>fildes</i> <i>command</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-flock/">flock</a></i>(2) system call.</dd> 
<dt>fork</dt> 
<dd>The <i><a href="/docs/linux/man/2-fork/">fork</a></i>(2) system call.</dd> 
<dt>fpathconf <i>fildes</i> <i>name</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fpathconf/">fpathconf</a></i>(3) system call.</dd> 
<dt>fpurge <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fpurge/">fpurge</a></i>(3) system call.</dd> 
<dt>fread <i>ptr</i> <i>size</i> <i>nmemb</i> <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) system call.</dd> 
<dt>fopen <i>pathname</i> <i>mode</i></dt> 
<dd>The <i>fopen</i>(2) system call. The <i>pathname</i> argument may need to be quoted to insulate white space and punctuation from the shell. The <i>mode</i> argument (a textual equivalent of the <i>open</i> system call's <i>flags</i> argument). See <i><a href="/docs/linux/man/3-fopen/">fopen</a></i>(3) for more information.</dd> 
<dt>fputc <i>c</i> [ <i>fp</i> ]</dt> 
<dd>The <i><a href="/docs/linux/man/3-fputc/">fputc</a></i>(3) system call.</dd> 
<dt>fputs <i>s</i> <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fputs/">fputs</a></i>(3) system call.</dd> 
<dt>freopen <i>pathname</i> <i>flags</i> <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) system call.</dd> 
<dt>fseek <i>fp</i> <i>offset</i> <i>whence</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fseek/">fseek</a></i>(3) system call.</dd> 
<dt>fseeko <i>fp</i> <i>offset</i> <i>whence</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fseeko/">fseeko</a></i>(3) system call.</dd> 
<dt>fsetpos <i>fp</i> <i>pos</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-fsetpos/">fsetpos</a></i>(3) system call.</dd> 
<dt>fstat <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-fstat/">fstat</a></i>(2) system call.</dd> 
<dt>fstatat <i>fildes</i> <i>pathname</i> <i>data</i> <i>flags</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-fstatat/">fstatat</a></i>(2) system call.</dd> 
<dt>fstatfs <i>fildes</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-fstatfs/">fstatfs</a></i>(2) system call.</dd> 
<dt>fstatvfs <i>fildes</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-fstatvfs/">fstatvfs</a></i>(2) system call.</dd> 
<dt>fsync <i>fildes</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-fsync/">fsync</a></i>(2) system call.</dd> 
<dt>ftell <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-ftell/">ftell</a></i>(3) system call.</dd> 
<dt>ftello <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-ftello/">ftello</a></i>(3) system call.</dd> 
<dt>ftime <i>tp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-ftime/">ftime</a></i>(3) system call.</dd> 
<dt>ftruncate <i>fildes</i> <i>length</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></i>(2) system call.</dd> 
<dt>futimens <i>fildes</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-futimens/">futimens</a></i>(3) system call.</dd> 
<dt>futimes <i>fildes</i> <i>tv[0]</i> <i>data[1]</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) system call.</dd> 
<dt>futimesat <i>fildes</i> <i>pathname</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-futimesat/">futimesat</a></i>(2) system call.</dd> 
<dt>getc <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-getc/">getc</a></i>(3) system call.</dd> 
<dt>getchar</dt> 
<dd>The <i><a href="/docs/linux/man/3-getchar/">getchar</a></i>(3) system call.</dd> 
<dt>getcwd <i>buf</i> <i>size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getcwd/">getcwd</a></i>(2) system call.</dd> 
<dt>getdomainname <i>data</i> <i>data_size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getdomainname/">getdomainname</a></i>(2) system call.</dd> 
<dt>getgrent</dt> 
<dd>The <i><a href="/docs/linux/man/3-getgrent/">getgrent</a></i>(3) system call.</dd> 
<dt>getgrouplist <i>user</i> <i>group</i> <i>groups</i> <i>ngroups</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-getgrouplist/">getgrouplist</a></i>(3) system call.</dd> 
<dt>getgroups <i>data_size</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getgroups/">getgroups</a></i>(2) system call.</dd> 
<dt>gethostbyname <i>name</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></i>(3) system call.</dd> 
<dt>gethostid</dt> 
<dd>The <i><a href="/docs/linux/man/3-gethostid/">gethostid</a></i>(3) system call.</dd> 
<dt>gethostname [ <i>data</i> <i>data_size</i> ]</dt> 
<dd>The <i><a href="/docs/linux/man/2-gethostname/">gethostname</a></i>(2) system call.</dd> 
<dt>getpeername <i>fildes</i> <i>sock_addr</i> <i>sock_addr_size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2) system call.</dd> 
<dt>getpgid <i>pid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getpgid/">getpgid</a></i>(2) system call.</dd> 
<dt>getpgrp <i>pid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2) system call.</dd> 
<dt>getpriority <i>which</i> <i>who</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getpriority/">getpriority</a></i>(2) system call.</dd> 
<dt>getresgid <i>rgid</i> <i>egid</i> <i>sgid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getresgid/">getresgid</a></i>(2) system call.</dd> 
<dt>getresuid <i>ruid</i> <i>euid</i> <i>suid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getresuid/">getresuid</a></i>(2) system call.</dd> 
<dt>getrlimit <i>resource</i> <i>rlim</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></i>(2) system call.</dd> 
<dt>getrusage <i>who</i> <i>usage</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getrusage/">getrusage</a></i>(2) system call.</dd> 
<dt>getsockname <i>fildes</i> [ <i>sock_addr</i> [ <i>sock_addr_size</i> ]]</dt> 
<dd>The <i><a href="/docs/linux/man/2-getsockname/">getsockname</a></i>(2) system call.</dd> 
<dt>getsockopt <i>fildes</i> <i>level</i> <i>name</i> <i>data</i> <i>data_size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) system call.</dd> 
<dt>gettimeofday [ <i>tv</i> [ <i>tz</i> ] ]</dt> 
<dd>The <i><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></i>(2) system call.</dd> 
<dt>getw <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-getw/">getw</a></i>(3) system call.</dd> 
<dt>iconv <i>cd</i> <i>inbuf</i> <i>inbytesleft</i> <i>outbuf</i> <i>outbytesleft</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) system call.</dd> 
<dt>iconv_close <i>cd</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-iconv_close/">iconv_close</a></i>(3) system call.</dd> 
<dt>iconv_open <i>tocode</i> <i>fromcode</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3) system call.</dd> 
<dt>ioctl <i>fildes</i> <i>request</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) system call.</dd> 
<dt>kill <i>pid</i> <i>sig</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-kill/">kill</a></i>(2) system call.</dd> 
<dt>lchmod <i>pathname</i> <i>mode</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-lchmod/">lchmod</a></i>(2) system call.</dd> 
<dt>lchown <i>pathname</i> <i>owner</i> <i>group</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-lchown/">lchown</a></i>(2) system call.</dd> 
<dt>lchownat <i>fildes</i> <i>pathname</i> <i>uid</i> <i>gid</i></dt> 
<dd>The <i>lchownat</i>(2) system call.</dd> 
<dt>link <i>oldpath</i> <i>newpath</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-link/">link</a></i>(2) system call.</dd> 
<dt>linkat <i>old_fildes</i> <i>old_path</i> <i>new_fildes</i> <i>new_path</i> <i>flags</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) system call.</dd> 
<dt>listen <i>fildes</i> <i>backlog</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-listen/">listen</a></i>(2) system call.</dd> 
<dt>lseek <i>fildes</i> <i>offset</i> <i>whence</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) system call.</dd> 
<dt>lstat <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-lstat/">lstat</a></i>(2) system call.</dd> 
<dt>lutimes <i>pathname</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-lutimes/">lutimes</a></i>(3) system call.</dd> 
<dt>malloc <i>size</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) system call.</dd> 
<dt>mkdir <i>pathname</i> [ <i>mode</i> ]</dt> 
<dd>The <i><a href="/docs/linux/man/2-mkdir/">mkdir</a></i>(2) system call.</dd> 
<dt>mkdtemp <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-mkdtemp/">mkdtemp</a></i>(3) system call.</dd> 
<dt>mknod <i>pathname</i> <i>mode</i> <i>dev</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-mknod/">mknod</a></i>(2) system call.</dd> 
<dt>mkostemp <i>templat</i> <i>flags</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-mkostemp/">mkostemp</a></i>(3) system call.</dd> 
<dt>mkstemp <i>templat</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></i>(3) system call.</dd> 
<dt>mktemp <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-mktemp/">mktemp</a></i>(3) system call.</dd> 
<dt>mmap <i>data</i> <i>data_size</i> <i>prot</i> <i>flags</i> <i>fildes</i> <i>offset</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call.</dd> 
<dt>mount <i>source</i> <i>target</i> <i>file_systems_type</i> <i>flags</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) system call.</dd> 
<dt>munmap <i>data</i> <i>data_size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-munmap/">munmap</a></i>(2) system call.</dd> 
<dt>nanosleep <i>req</i> <i>rem</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></i>(2) system call.</dd> 
<dt>nice <i>inc</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-nice/">nice</a></i>(2) system call.</dd> 
<dt>open <i>pathname</i> <i>flags</i> [ <i>mode</i> ]</dt> 
<dd>The <i><a href="/docs/linux/man/2-open/">open</a></i>(2) system call. The <i>pathname</i> argument may need to be quoted to insulate white space and punctuation from the shell. The <i>flags</i> argument may be numeric or symbolic. The <i>mode</i> argument may be numeric or symbolic.</dd> 
<dt>openat <i>fildes</i> <i>pathname</i> <i>flags</i> <i>mode</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-openat/">openat</a></i>(2) system call. The <i>flags</i> argument may be numeric or symbolic. The <i>mode</i> argument may be numeric or symbolic.</dd> 
<dt>opendir <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) system call.</dd> 
<dt>pathconf <i>pathname</i> <i>name</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3) system call.</dd> 
<dt>pclose <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) system call.</dd> 
<dt>pipe <i>pipefd</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-pipe/">pipe</a></i>(2) system call.</dd> 
<dt>pipe2 <i>fildes</i> <i>flags</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-pipe2/">pipe2</a></i>(2) system call.</dd> 
<dt>poll <i>fds</i> <i>nfds</i> <i>timeout</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-poll/">poll</a></i>(2) system call.</dd> 
<dt>popen <i>command</i> <i>flags</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) system call.</dd> 
<dt>pread <i>fildes</i> <i>data</i> <i>data_size</i> <i>offset</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-pread/">pread</a></i>(2) system call.</dd> 
<dt>ptrace <i>request</i> <i>pid</i> <i>addr</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-ptrace/">ptrace</a></i>(2) system call.</dd> 
<dt>putc <i>c</i> <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-putc/">putc</a></i>(3) system call.</dd> 
<dt>putchar <i>c</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-putchar/">putchar</a></i>(3) system call.</dd> 
<dt>putenv <i>string</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-putenv/">putenv</a></i>(3) system call.</dd> 
<dt>puts <i>s</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-puts/">puts</a></i>(3) system call.</dd> 
<dt>putw <i>value</i> <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-putw/">putw</a></i>(3) system call.</dd> 
<dt>pwrite <i>fildes</i> <i>data</i> <i>data_size</i> <i>offset</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) system call.</dd> 
<dt>raise <i>sig</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-raise/">raise</a></i>(3) system call.</dd> 
<dt>read <i>fildes</i> <i>data</i> <i>data‐size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-read/">read</a></i>(2) system call.</dd> 
<dt>realloc <i>ptr</i> <i>size</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-realloc/">realloc</a></i>(3) system call.</dd> 
<dt>realpath <i>pathname</i> <i>resolved_pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-realpath/">realpath</a></i>(3) system call.</dd> 
<dt>rename <i>oldpath</i> <i>newpath</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call.</dd> 
<dt>readv <i>fildes</i> <i>iov</i> ...</dt> 
<dd>The <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) system call.</dd> 
<dt>select <i>nfds</i> <i>readfds</i> <i>writefds</i> <i>exceptfds</i> <i>timeout</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt>setbuf <i>fp</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-setbuf/">setbuf</a></i>(3) system call.</dd> 
<dt>setbuffer <i>fp</i> <i>data</i> <i>size</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-setbuffer/">setbuffer</a></i>(3) system call.</dd> 
<dt>setdomainname <i>data</i> <i>data_size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setdomainname/">setdomainname</a></i>(2) system call.</dd> 
<dt>setenv <i>name</i> <i>value</i> <i>overwrite</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-setenv/">setenv</a></i>(3) system call.</dd> 
<dt>setgid <i>gid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setgid/">setgid</a></i>(2) system call.</dd> 
<dt>setgrent</dt> 
<dd>The <i><a href="/docs/linux/man/3-setgrent/">setgrent</a></i>(3) system call.</dd> 
<dt>setgroups <i>data_size</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setgroups/">setgroups</a></i>(2) system call.</dd> 
<dt>sethostname <i>name</i> [ <i>name_size</i> ]</dt> 
<dd>The <i><a href="/docs/linux/man/2-sethostname/">sethostname</a></i>(2) system call.</dd> 
<dt>setlinebuf <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-setlinebuf/">setlinebuf</a></i>(3) system call.</dd> 
<dt>setpgid [ <i>pid</i> [ <i>pgid</i> ]]</dt> 
<dd>The <i><a href="/docs/linux/man/2-setpgid/">setpgid</a></i>(2) system call.</dd> 
<dt>setpgrp <i>pid</i> <i>pgid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) system call.</dd> 
<dt>setpriority <i>which</i> <i>who</i> <i>prio</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) system call.</dd> 
<dt>setregid <i>rgid</i> <i>egid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) system call.</dd> 
<dt>setreuid <i>ruid</i> <i>euid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setreuid/">setreuid</a></i>(2) system call.</dd> 
<dt>setresgid <i>rgid</i> <i>egid</i> <i>sgid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setresgid/">setresgid</a></i>(2) system call.</dd> 
<dt>setresuid <i>ruid</i> <i>euid</i> <i>suid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setresuid/">setresuid</a></i>(2) system call.</dd> 
<dt>setreuid <i>ruid</i> <i>euid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setreuid/">setreuid</a></i>(2) system call.</dd> 
<dt>setsid</dt> 
<dd>The <i><a href="/docs/linux/man/2-setsid/">setsid</a></i>(2) system call.</dd> 
<dt>setsockopt <i>fildes</i> <i>level</i> <i>name</i> <i>data</i> <i>data_size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></i>(2) system call.</dd> 
<dt>settimeofday <i>tv</i> <i>tz</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></i>(2) system call.</dd> 
<dt>setuid <i>uid</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-setuid/">setuid</a></i>(2) system call.</dd> 
<dt>setvbuf <i>fp</i> <i>data</i> <i>mode</i> <i>size</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) system call.</dd> 
<dt>shmat <i>shmid</i> <i>shmaddr</i> <i>shmflg</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-shmat/">shmat</a></i>(2) system call.</dd> 
<dt>shmctl <i>shmid</i> <i>command</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-shmctl/">shmctl</a></i>(2) system call.</dd> 
<dt>signalfd <i>fildes</i> <i>mask</i> <i>flags</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-signalfd/">signalfd</a></i>(2) system call.</dd> 
<dt>sleep <i>seconds</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-sleep/">sleep</a></i>(3) system call.</dd> 
<dt>socket <i>domain</i> <i>type</i> <i>protocol</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-socket/">socket</a></i>(2) system call.</dd> 
<dt>socketpair <i>domain</i> <i>type</i> <i>protocol</i> <i>sv</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) system call.</dd> 
<dt>stat <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) system call.</dd> 
<dt>statfs <i>pathname</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-statfs/">statfs</a></i>(2) system call.</dd> 
<dt>statvfs <i>pathname</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-statvfs/">statvfs</a></i>(2) system call.</dd> 
<dt>stime <i>t</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-stime/">stime</a></i>(2) system call.</dd> 
<dt>strcoll <i>s1</i> <i>s2</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strcoll/">strcoll</a></i>(3) system call.</dd> 
<dt>strdup <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strdup/">strdup</a></i>(3) system call.</dd> 
<dt>strerror</dt> 
<dd>The error given will be printed out with all known detail.</dd> 
<dt>strndup <i>data</i> <i>data_size</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strndup/">strndup</a></i>(3) system call.</dd> 
<dt>strtod <i>nptr</i> <i>endptr</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strtod/">strtod</a></i>(3) system call.</dd> 
<dt>strtof <i>nptr</i> <i>endptr</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strtof/">strtof</a></i>(3) system call.</dd> 
<dt>strtol <i>nptr</i> <i>endptr</i> <i>base</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strtol/">strtol</a></i>(3) system call.</dd> 
<dt>strtold <i>nptr</i> <i>endptr</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strtold/">strtold</a></i>(3) system call.</dd> 
<dt>strtoll <i>nptr</i> <i>endptr</i> <i>base</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strtoll/">strtoll</a></i>(3) system call.</dd> 
<dt>strtoul <i>nptr</i> <i>endptr</i> <i>base</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strtoul/">strtoul</a></i>(3) system call.</dd> 
<dt>strtoull <i>nptr</i> <i>endptr</i> <i>base</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-strtoull/">strtoull</a></i>(3) system call.</dd> 
<dt>symlink <i>oldpath</i> <i>newpath</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-symlink/">symlink</a></i>(2) system call.</dd> 
<dt>system <i>command</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-system/">system</a></i>(3) system call.</dd> 
<dt>tcdrain <i>fildes</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-tcdrain/">tcdrain</a></i>(3) system call.</dd> 
<dt>tcflow <i>fildes</i> <i>action</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) system call.</dd> 
<dt>tcflush <i>fildes</i> <i>selector</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-tcflush/">tcflush</a></i>(3) system call.</dd> 
<dt>tcgetattr <i>fildes</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-tcgetattr/">tcgetattr</a></i>(3) system call.</dd> 
<dt>tcsendbreak <i>fildes</i> <i>duration</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-tcsendbreak/">tcsendbreak</a></i>(3) system call.</dd> 
<dt>tcsetattr <i>fildes</i> <i>options</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-tcsetattr/">tcsetattr</a></i>(3) system call.</dd> 
<dt>telldir <i>dir</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-telldir/">telldir</a></i>(3) system call.</dd> 
<dt>tempnam <i>dir</i> <i>prefix</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) system call.</dd> 
<dt>time <i>t</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-time/">time</a></i>(2) system call.</dd> 
<dt>timerfd_create <i>clockid</i> <i>flags</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></i>(2) system call.</dd> 
<dt>tmpfile</dt> 
<dd>The <i><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></i>(3) system call.</dd> 
<dt>tmpnam <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></i>(3) system call.</dd> 
<dt>truncate <i>pathname</i> <i>size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) system call.</dd> 
<dt>usleep <i>usec</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-usleep/">usleep</a></i>(3) system call.</dd> 
<dt>uname <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-uname/">uname</a></i>(2) system call.</dd> 
<dt>ungetc <i>c</i> <i>fp</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-ungetc/">ungetc</a></i>(3) system call.</dd> 
<dt>unlink <i>pathname</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-unlink/">unlink</a></i>(2) system call.</dd> 
<dt>unsetenv <i>name</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-unsetenv/">unsetenv</a></i>(3) system call.</dd> 
<dt>ustat <i>dev</i> <i>ubuf</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-ustat/">ustat</a></i>(2) system call.</dd> 
<dt>utime <i>pathname</i> [ <i>times</i> ]</dt> 
<dd>The <i><a href="/docs/linux/man/2-utime/">utime</a></i>(2) system call.</dd> 
<dt>utimens <i>pathname</i> [ <i>data</i> ]</dt> 
<dd>The <i>utimens</i>(2) system call.</dd> 
<dt>utimensat [ <i>fildes</i> ] <i>pathname</i> [ <i>data</i> [ <i>flags</i> ]]</dt> 
<dd>The <i><a href="/docs/linux/man/2-utimensat/">utimensat</a></i>(2) system call.</dd> 
<dt>utimes <i>pathname</i> <i>data</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-utimes/">utimes</a></i>(2) system call.</dd> 
<dt>vasprintf <i>data</i> <i>format</i> <i>ap</i></dt> 
<dd>The <i><a href="/docs/linux/man/3-vasprintf/">vasprintf</a></i>(3) system call.</dd> 
<dt>vfork</dt> 
<dd>The <i><a href="/docs/linux/man/2-vfork/">vfork</a></i>(2) system call.</dd> 
<dt>wait <i>status</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-wait/">wait</a></i>(2) system call.</dd> 
<dt>wait3 <i>status</i> <i>options</i> <i>rusage</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-wait3/">wait3</a></i>(2) system call.</dd> 
<dt>wait4 <i>pid</i> <i>status</i> <i>options</i> <i>rusage</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-wait4/">wait4</a></i>(2) system call.</dd> 
<dt>waitpid <i>pid</i> <i>status</i> <i>options</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-waitpid/">waitpid</a></i>(2) system call.</dd> 
<dt>write <i>fildes</i> <i>data</i> <i>data‐size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-write/">write</a></i>(2) system call.</dd> 
<dt>writev <i>fildes</i> <i>data</i> <i>data‐size</i></dt> 
<dd>The <i><a href="/docs/linux/man/2-writev/">writev</a></i>(2) system call.</dd>
</dl>
<p>Do not include the perentheses used to make the call.</p> <h2>OPTIONS</h2>
<p>The explain command understands the following options:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>The exit staus, success or fail, will be printed immediately before the <i>access</i> command terminates.</dd> 
<dt><b>-e</b> <i>number</i></dt> 
<dd>The value of <i>errno</i> as a number (<i>e.g.</i> 2), or as a symbol (<i>e.g.</i> ENOENT), or as the text of its meaning (<i>e.g.</i> No such file or directory<i>).</i> <i>You will need quotes to insulate spaces and punctuation from the shell.</i></dd> 
<dt><b>-V</b></dt> 
<dd>Print the version of the <i>explain</i> executing.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The explain command exits with status 1 on any error. The explain command only exits with status 0 if there are no errors.</p> <h2>COPYRIGHT</h2>
<p>explain version 1.4 <br/> Copyright (C) 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>

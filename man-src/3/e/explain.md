---
title: "explain(3)"
name: "explain"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain/"
description: "libexplain – Explain errno values returned by libc functions"
---

<p>libexplain – Explain errno values returned by libc functions</p> <h2>SYNOPSIS</h2>
<pre><code>cc ... -lexplain;
#include &lt;libexplain/libexplain.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The libexplain library exists to give explanations of error reported by system calls. The error message returned by <i><a href="/docs/linux/man/3-strerror/">strerror</a></i>(3) tend to be quite cryptic. By providing a specific error report for each system call, a more detailed error message is possible, usually identifying and describing the specific cause from amongst the numerous meanings each <i>errno</i> value maps to.</p> <h3>Race Condition</h3>
<p>The explanation of the cause of an error is dependent on the environment of the error to remain unchanged, so that when libexplain gets around to looking for the cause, the cause is still there. On a running system, and particularly a multi‐user system, this is not always possible.</p>
<p>If an incorrect explanation is provided, it is possible that the cause is no longer present.</p> <h3>Compiling</h3>
<p>Assuming the library header files has been installed into /usr/include, and the library files have been installed into /usr/lib, compiling against libexplain requires no special -I options.</p>
<p>When linking your pograms, add -lexplain to the list of libraries at the end of your link line.</p>
<p>cc ... -lexplain</p>
<p>When you configure your package with GNU Autoconf, you need the large file support macro</p>
<p>AC_SYS_LARGEFILE</p>
<p>If you aren't using GNU Autoconf, you will have to work out the needed large file support requirements yourdelf.</p>
<p>There is a <i>pkg‐config</i>(1) package for you to use, too:</p>
<p>CFLAGS=&quot;$CFLAGS `pkg-config libexplain --cflags`&quot; LIBS=&quot;$LIBS `pkg-config libexplain --libs`&quot;</p><p>This can make figuring out the command line requirements much easier.</p><h3>Environment Variable</h3>
<p>The EXPLAIN_OPTIONS environment variable may be used to control some of the content in the messages. Options are separated by comma (“,”) characters.</p>
<p>There are three ways to set an option:</p>
<dl> 
<dt>1.</dt> 
<dd>The form “<i>name</i>=<i>value</i>” may be used explicitly. The values “true” and “false” are used for boolean options.</dd> 
<dt>2.</dt> 
<dd>An option name alone is interpreted to mean “<i>name</i>=true”.</dd> 
<dt>3.</dt> 
<dd>The form “no‐<i>name</i>” is interpreted to mean “<i>name</i>=false”.</dd>
</dl>
<p>The following options are available:</p>
<dl> 
<dt>debug</dt> 
<dd>Additional debugging messages for libexplain developers. Not generally useful to clients of the library. <br/> Default: false.</dd> 
<dt>extra‐device‐info</dt> 
<dd>Additional information for block and character special devices is printed when naming a file and its type. <br/> Default: true</dd> 
<dt>numeric‐errno</dt> 
<dd>This option includes the numeric <i>errno</i> value in the message, <i>e.g.</i> “(2, ENOENT)” rather than “(ENOENT)”. Disabling this option is generally of use in automated testing, to prevent UNIX dialect differences from producing false negatives. <br/> Default: true</dd> 
<dt>dialect‐specific</dt> 
<dd>This controls the presence of explanatory text specific to a particular UNIX dialect. It also suppresses printing system specific maximums. Disabling this option is generally of use in automated testing, to prevent UNIX dialect differences from producing false negatives. <br/> Default: true.</dd> 
<dt>hanging‐indent</dt> 
<dd>This controls the hanging indent depth used for error message wrapping. By default no hanging indent is used, but this can sometimes obfuscate the end of one error message and the beginning of another. A hanging indent results in continuation lines starting with white spoace, similar to RFC822 headers. A value of 0 means no hanging indent (all lines flush with left margin). A common value to use is 4: it doesn't consume to much of each line, and it is a clear indent. The program may choose to override the environment variable using the <i>explain_option_hanging_indent_set</i>(3) function. The hanging indent is limited to 10% of the terminal width. <br/> Default: 0</dd> 
<dt>internal‐strerror</dt> 
<dd>This option controls the source of system error message texts. If false, it uses <i>strerrorP(3) for the text.</i> <i>If true, it uses internal string for the text.</i> <i>This is mostly of use for automated testing, to avoid false negatives</i> <i>induced by inconsistencies across Unix implementations.</i> <br/> Default: false.</dd> 
<dt>program‐name</dt> 
<dd>This option controls the inclusion of the program name at the start of error messages, by the explain_*_or_die and explain_*_on_error functions. This helps users understand which command is throwing the error. Disabling this option may be of some interest to script writers. Program developers can use the <i>explain_program_name_set</i>(3) function to set the name of the command, if they wish to override the name that libexplain would otherwise obtain from the operating system. Program developers can use the <i>explain_program_name_assemble</i>(3) function to trump this option. <br/> Default: true.</dd> 
<dt>symbolic‐mode‐bits</dt> 
<dd>This option controls how permission mode bits are represented in error messages. Setting this option to true will cause symbolic names to be printed (<i>e.g.</i> S_IRUSR | S_IWUSR | S_IRGRP | S_IROTH). Setting this option to false will cause octal values to be printed (<i>e.g.</i> 0644). <br/> Default: false.</dd>
</dl> <h2>Supported System Calls</h2>
<p>Each supported system call has its own <i>man</i> page.</p>
<dl> 
<dt><i>explain_accept</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-accept/">accept</a></i>(2) errors</dd> 
<dt><i>explain_accept_or_die</i>(3)</dt> 
<dd>accept a connection on a socket and report errors</dd> 
<dt><i>explain_accept4</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) errors</dd> 
<dt><i>explain_accept4_or_die</i>(3)</dt> 
<dd>accept a connection on a socket and report errors</dd> 
<dt><i>explain_access</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-access/">access</a></i>(2) errors</dd> 
<dt><i>explain_access_or_die</i>(3)</dt> 
<dd>check permissions for a file and report errors</dd> 
<dt><i>explain_acct</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-acct/">acct</a></i>(2) errors</dd> 
<dt><i>explain_acct_or_die</i>(3)</dt> 
<dd>process accounting control and report errors</dd> 
<dt><i>explain_acl_from_text</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-acl_from_text/">acl_from_text</a></i>(3) errors</dd> 
<dt><i>explain_acl_from_text_or_die</i>(3)</dt> 
<dd>create an ACL from text and report errors</dd> 
<dt><i>explain_acl_get_fd</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-acl_get_fd/">acl_get_fd</a></i>(3) errors</dd> 
<dt><i>explain_acl_get_fd_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/3-acl_get_fd/">acl_get_fd</a></i>(3) and report errors</dd> 
<dt><i>explain_acl_get_file</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a></i>(3) errors</dd> 
<dt><i>explain_acl_get_file_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a></i>(3) and report errors</dd> 
<dt><i>explain_acl_set_fd</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a></i>(3) errors</dd> 
<dt><i>explain_acl_set_fd_or_die</i>(3)</dt> 
<dd>set an ACL by file descriptor and report errors</dd> 
<dt><i>explain_acl_set_file</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-acl_set_file/">acl_set_file</a></i>(3) errors</dd> 
<dt><i>explain_acl_set_file_or_die</i>(3)</dt> 
<dd>set an ACL by filename and report errors</dd> 
<dt><i>explain_acl_to_text</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-acl_to_text/">acl_to_text</a></i>(3) errors</dd> 
<dt><i>explain_acl_to_text_or_die</i>(3)</dt> 
<dd>convert an ACL to text and report errors</dd> 
<dt><i>explain_adjtime</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-adjtime/">adjtime</a></i>(2) errors</dd> 
<dt><i>explain_adjtime_or_die</i>(3)</dt> 
<dd>smoothly tune kernel clock and report errors</dd> 
<dt><i>explain_adjtimex</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></i>(2) errors</dd> 
<dt><i>explain_adjtimex_or_die</i>(3)</dt> 
<dd>tune kernel clock and report errors</dd> 
<dt><i>explain_asprintf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-asprintf/">asprintf</a></i>(3) errors</dd> 
<dt><i>explain_asprintf_or_die</i>(3)</dt> 
<dd>print to allocated string and report errors</dd> 
<dt><i>explain_bind</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-bind/">bind</a></i>(2) errors</dd> 
<dt><i>explain_bind_or_die</i>(3)</dt> 
<dd>bind a name to a socket and report errors</dd> 
<dt><i>explain_calloc</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-calloc/">calloc</a></i>(3) errors</dd> 
<dt><i>explain_calloc_or_die</i>(3)</dt> 
<dd>Allocate and clear memory and report errors</dd> 
<dt><i>explain_chdir</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-chdir/">chdir</a></i>(2) errors</dd> 
<dt><i>explain_chdir_or_die</i>(3)</dt> 
<dd>change working directory and report errors</dd> 
<dt><i>explain_chmod</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-chmod/">chmod</a></i>(2) errors</dd> 
<dt><i>explain_chmod_or_die</i>(3)</dt> 
<dd>change permissions of a file and report errors</dd> 
<dt><i>explain_chown</i>(3)</dt> 
<dd>Explain <i>chown</i> errors</dd> 
<dt><i>explain_chown_or_die</i>(3)</dt> 
<dd>change ownership of a file and report errors</dd> 
<dt><i>explain_chroot</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-chroot/">chroot</a></i>(2) errors</dd> 
<dt><i>explain_chroot_or_die</i>(3)</dt> 
<dd>change root directory and report errors</dd> 
<dt><i>explain_close</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-close/">close</a></i>(2) errors</dd> 
<dt><i>explain_close_or_die</i>(3)</dt> 
<dd>close a file descriptor and report errors</dd> 
<dt><i>explain_closedir</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-closedir/">closedir</a></i>(3) errors</dd> 
<dt><i>explain_closedir_or_die</i>(3)</dt> 
<dd>close a directory and report errors</dd> 
<dt><i>explain_connect</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-connect/">connect</a></i>(2) errors</dd> 
<dt><i>explain_connect_or_die</i>(3)</dt> 
<dd>initiate a connection on a socket and report errors</dd> 
<dt><i>explain_creat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-creat/">creat</a></i>(2) errors</dd> 
<dt><i>explain_creat_or_die</i>(3)</dt> 
<dd>create and open a file and report errors</dd> 
<dt><i>explain_dirfd</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-dirfd/">dirfd</a></i>(3) errors</dd> 
<dt><i>explain_dirfd_or_die</i>(3)</dt> 
<dd>get directory stream file descriptor and report errors</dd> 
<dt><i>explain_dup</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-dup/">dup</a></i>(2) errors</dd> 
<dt><i>explain_dup_or_die</i>(3)</dt> 
<dd>duplicate a file descriptor and report errors</dd> 
<dt><i>explain_dup2</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-dup2/">dup2</a></i>(2) errors</dd> 
<dt><i>explain_dup2_or_die</i>(3)</dt> 
<dd>duplicate a file descriptor and report errors</dd> 
<dt><i>explain_endgrent</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-endgrent/">endgrent</a></i>(3) errors</dd> 
<dt><i>explain_endgrent_or_die</i>(3)</dt> 
<dd>finish group file accesses and report errors</dd> 
<dt><i>explain_eventfd</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-eventfd/">eventfd</a></i>(2) errors</dd> 
<dt><i>explain_eventfd_or_die</i>(3)</dt> 
<dd>create a file descriptor for event notification and report errors</dd> 
<dt><i>explain_execlp</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-execlp/">execlp</a></i>(3) errors</dd> 
<dt><i>explain_execlp_or_die</i>(3)</dt> 
<dd>execute a file and report errors</dd> 
<dt><i>explain_execv</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-execv/">execv</a></i>(3) errors</dd> 
<dt><i>explain_execv_or_die</i>(3)</dt> 
<dd>execute a file and report errors</dd> 
<dt><i>explain_execve</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-execve/">execve</a></i>(2) errors</dd> 
<dt><i>explain_execve_or_die</i>(3)</dt> 
<dd>execute program and report errors</dd> 
<dt><i>explain_execvp</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-execvp/">execvp</a></i>(3) errors</dd> 
<dt><i>explain_execvp_or_die</i>(3)</dt> 
<dd>execute program and report errors</dd> 
<dt><i>explain_exit</i>(3)</dt> 
<dd>print an explanation of exit status before exiting</dd> 
<dt><i>explain_fchdir</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fchdir/">fchdir</a></i>(2) errors</dd> 
<dt><i>explain_fchmod</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fchmod/">fchmod</a></i>(2) errors</dd> 
<dt><i>explain_fchmod_or_die</i>(3)</dt> 
<dd>change permissions of an open file and report errors</dd> 
<dt><i>explain_fchown</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fchown/">fchown</a></i>(2) errors</dd> 
<dt><i>explain_fchown_or_die</i>(3)</dt> 
<dd>change ownership of a file and report errors</dd> 
<dt><i>explain_fchownat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fchownat/">fchownat</a></i>(2) errors</dd> 
<dt><i>explain_fchownat_or_die</i>(3)</dt> 
<dd>change ownership of a file relative to a directory and report errors</dd> 
<dt><i>explain_fclose</i>(3)</dt> 
<dd>Explain <i>fclose</i>(2) errors</dd> 
<dt><i>explain_fclose_or_die</i>(3)</dt> 
<dd>close a stream and report errors</dd> 
<dt><i>explain_fcntl</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fcntl/">fcntl</a></i>(2) errors</dd> 
<dt><i>explain_fcntl_or_die</i>(3)</dt> 
<dd>Manipulate a file descriptor and report errors</dd> 
<dt><i>explain_fdopen</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) errors</dd> 
<dt><i>explain_fdopen_or_die</i>(3)</dt> 
<dd>stream open function and report errors</dd> 
<dt><i>explain_fdopendir</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fdopendir/">fdopendir</a></i>(3) errors</dd> 
<dt><i>explain_fdopendir_or_die</i>(3)</dt> 
<dd>open a directory and report errors</dd> 
<dt><i>explain_feof</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-feof/">feof</a></i>(3) errors</dd> 
<dt><i>explain_feof_or_die</i>(3)</dt> 
<dd>check and reset stream status and report errors</dd> 
<dt><i>explain_ferror</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-ferror/">ferror</a></i>(3) errors</dd> 
<dt><i>explain_ferror_or_die</i>(3)</dt> 
<dd>check stream status and report errors</dd> 
<dt><i>explain_fflush</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fflush/">fflush</a></i>(3) errors</dd> 
<dt><i>explain_fflush_or_die</i>(3)</dt> 
<dd>flush a stream and report errors</dd> 
<dt><i>explain_fgetc</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fgetc/">fgetc</a></i>(3) errors</dd> 
<dt><i>explain_fgetc_or_die</i>(3)</dt> 
<dd>input of characters and report errors</dd> 
<dt><i>explain_fgetpos</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fgetpos/">fgetpos</a></i>(3) errors</dd> 
<dt><i>explain_fgetpos_or_die</i>(3)</dt> 
<dd>reposition a stream and report errors</dd> 
<dt><i>explain_fgets</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fgets/">fgets</a></i>(3) errors</dd> 
<dt><i>explain_fgets_or_die</i>(3)</dt> 
<dd>input of strings and report errors</dd> 
<dt><i>explain_fileno</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fileno/">fileno</a></i>(3) errors</dd> 
<dt><i>explain_fileno_or_die</i>(3)</dt> 
<dd>check and reset stream status and report errors</dd> 
<dt><i>explain_flock</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-flock/">flock</a></i>(2) errors</dd> 
<dt><i>explain_flock_or_die</i>(3)</dt> 
<dd>apply or remove an advisory lock on an open file and report errors</dd> 
<dt><i>explain_fopen</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fopen/">fopen</a></i>(3) errors</dd> 
<dt><i>explain_fopen_or_die</i>(2)</dt> 
<dd>open files and report errors</dd> 
<dt><i>explain_fork</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fork/">fork</a></i>(2) errors</dd> 
<dt><i>explain_fork_or_die</i>(3)</dt> 
<dd>create a child process and report errors</dd> 
<dt><i>explain_fpathconf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fpathconf/">fpathconf</a></i>(3) errors</dd> 
<dt><i>explain_fpathconf_or_die</i>(3)</dt> 
<dd>get configuration values for files and report errors</dd> 
<dt><i>explain_fprintf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fprintf/">fprintf</a></i>(3) errors</dd> 
<dt><i>explain_fprintf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd> 
<dt><i>explain_fpurge</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fpurge/">fpurge</a></i>(3) errors</dd> 
<dt><i>explain_fpurge_or_die</i>(3)</dt> 
<dd>purge a stream and report errors</dd> 
<dt><i>explain_fputc</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fputc/">fputc</a></i>(3) errors</dd> 
<dt><i>explain_fputc_or_die</i>(3)</dt> 
<dd>output of characters and report errors</dd> 
<dt><i>explain_fputs</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fputs/">fputs</a></i>(3) errors</dd> 
<dt><i>explain_fputs_or_die</i>(3)</dt> 
<dd>write a string to a stream and report errors</dd> 
<dt><i>explain_fread</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fread/">fread</a></i>(3) errors</dd> 
<dt><i>explain_fread_or_die</i>(3)</dt> 
<dd>binary stream input and report errors</dd> 
<dt><i>explain_freopen</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-freopen/">freopen</a></i>(3) errors</dd> 
<dt><i>explain_freopen_or_die</i>(3)</dt> 
<dd>open files and report errors</dd> 
<dt><i>explain_fseek</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fseek/">fseek</a></i>(3) errors</dd> 
<dt><i>explain_fseek_or_die</i>(3)</dt> 
<dd>reposition a stream and report errors</dd> 
<dt><i>explain_fseeko</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fseeko/">fseeko</a></i>(3) errors</dd> 
<dt><i>explain_fseeko_or_die</i>(3)</dt> 
<dd>seek to or report file position and report errors</dd> 
<dt><i>explain_fsetpos</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fsetpos/">fsetpos</a></i>(3) errors</dd> 
<dt><i>explain_fsetpos_or_die</i>(3)</dt> 
<dd>reposition a stream and report errors</dd> 
<dt><i>explain_fstat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fstat/">fstat</a></i>(3) errors</dd> 
<dt><i>explain_fstat_or_die</i>(3)</dt> 
<dd>get file status and report errors</dd> 
<dt><i>explain_fstatat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fstatat/">fstatat</a></i>(2) errors</dd> 
<dt><i>explain_fstatat_or_die</i>(3)</dt> 
<dd>get file status relative to a directory file descriptor and report errors</dd> 
<dt><i>explain_fstatfs</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fstatfs/">fstatfs</a></i>(2) errors</dd> 
<dt><i>explain_fstatfs_or_die</i>(3)</dt> 
<dd>get file system statistics and report errors</dd> 
<dt><i>explain_fstatvfs</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fstatvfs/">fstatvfs</a></i>(2) errors</dd> 
<dt><i>explain_fstatvfs_or_die</i>(3)</dt> 
<dd>get file system statistics and report errors</dd> 
<dt><i>explain_fsync</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-fsync/">fsync</a></i>(2) errors</dd> 
<dt><i>explain_fsync_or_die</i>(3)</dt> 
<dd>synchronize a file's in‐core state with storage device and report errors</dd> 
<dt><i>explain_ftell</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-ftell/">ftell</a></i>(3) errors</dd> 
<dt><i>explain_ftell_or_die</i>(3)</dt> 
<dd>get stream position and report errors</dd> 
<dt><i>explain_ftello</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-ftello/">ftello</a></i>(3) errors</dd> 
<dt><i>explain_ftello_or_die</i>(3)</dt> 
<dd>get stream position and report errors</dd> 
<dt><i>explain_ftime</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-ftime/">ftime</a></i>(3) errors</dd> 
<dt><i>explain_ftime_or_die</i>(3)</dt> 
<dd>return date and time and report errors</dd> 
<dt><i>explain_ftruncate</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></i>(2) errors</dd> 
<dt><i>explain_ftruncate_or_die</i>(3)</dt> 
<dd>truncate a file to a specified length and report errors</dd> 
<dt><i>explain_futimens</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-futimens/">futimens</a></i>(3) errors</dd> 
<dt><i>explain_futimens_or_die</i>(3)</dt> 
<dd>change file timestamps with nanosecond precision and report errors</dd> 
<dt><i>explain_futimes</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) errors</dd> 
<dt><i>explain_futimes_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/3-futimes/">futimes</a></i>(3) and report errors</dd> 
<dt><i>explain_futimesat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-futimesat/">futimesat</a></i>(2) errors</dd> 
<dt><i>explain_futimesat_or_die</i>(3)</dt> 
<dd>change timestamps of a file relative to a directory and report errors</dd> 
<dt><i>explain_fwrite</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-fwrite/">fwrite</a></i>(3) errors</dd> 
<dt><i>explain_fwrite_or_die</i>(3)</dt> 
<dd>binary stream output and report errors</dd> 
<dt><i>explain_futimesat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-futimesat/">futimesat</a></i>(2) errors</dd> 
<dt><i>explain_futimesat_or_die</i>(3)</dt> 
<dd>change timestamps of a file relative to a directory and report errors</dd> 
<dt><i>explain_getaddrinfo</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) errors</dd> 
<dt><i>explain_getaddrinfo_or_die</i>(3)</dt> 
<dd>network address and and report errors</dd> 
<dt><i>explain_getc</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-getc/">getc</a></i>(3) errors</dd> 
<dt><i>explain_getc_or_die</i>(3)</dt> 
<dd>input of characters and report errors</dd> 
<dt><i>explain_getchar</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-getchar/">getchar</a></i>(3) errors</dd> 
<dt><i>explain_getchar_or_die</i>(3)</dt> 
<dd>input of characters and report errors</dd> 
<dt><i>explain_getcwd</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getcwd/">getcwd</a></i>(2) errors</dd> 
<dt><i>explain_getdomainname</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getdomainname/">getdomainname</a></i>(2) errors</dd> 
<dt><i>explain_getdomainname_or_die</i>(3)</dt> 
<dd>get domain name and report errors</dd> 
<dt><i>explain_getgrent</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-getgrent/">getgrent</a></i>(3) errors</dd> 
<dt><i>explain_getgrent_or_die</i>(3)</dt> 
<dd>get group file entry and report errors</dd> 
<dt><i>explain_getgrouplist</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-getgrouplist/">getgrouplist</a></i>(3) errors</dd> 
<dt><i>explain_getgrouplist_or_die</i>(3)</dt> 
<dd>get list of groups to which a user belongs and report errors</dd> 
<dt><i>explain_getgroups</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getgroups/">getgroups</a></i>(2) errors</dd> 
<dt><i>explain_getgroups_or_die</i>(3)</dt> 
<dd>get list of supplementary group IDs and report errors</dd> 
<dt><i>explain_getcwd_or_die</i>(3)</dt> 
<dd>Get current working directory and report errors</dd> 
<dt><i>explain_gethostbyname</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></i>(3) errors</dd> 
<dt><i>explain_gethostbyname_or_die</i>(3)</dt> 
<dd>get host address given host name and report errors</dd> 
<dt><i>explain_gethostid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-gethostid/">gethostid</a></i>(3) errors</dd> 
<dt><i>explain_gethostid_or_die</i>(3)</dt> 
<dd>get the unique identifier of the current host and report errors</dd> 
<dt><i>explain_gethostname</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-gethostname/">gethostname</a></i>(2) errors</dd> 
<dt><i>explain_gethostname_or_die</i>(3)</dt> 
<dd>get hostname and report errors</dd> 
<dt><i>explain_getpeername</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2) errors</dd> 
<dt><i>explain_getpeername_or_die</i>(3)</dt> 
<dd>Execute<i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2) and report errors</dd> 
<dt><i>explain_getpgid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getpgid/">getpgid</a></i>(2) errors</dd> 
<dt><i>explain_getpgid_or_die</i>(3)</dt> 
<dd>get process group and report errors</dd> 
<dt><i>explain_getpgrp</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></i>(2) errors</dd> 
<dt><i>explain_getpgrp_or_die</i>(3)</dt> 
<dd>get process group and report errors</dd> 
<dt><i>explain_getpriority</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getpriority/">getpriority</a></i>(2) errors</dd> 
<dt><i>explain_getpriority_or_die</i>(3)</dt> 
<dd>get program scheduling priority and report errors</dd> 
<dt><i>explain_getresgid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getresgid/">getresgid</a></i>(2) errors</dd> 
<dt><i>explain_getresgid_or_die</i>(3)</dt> 
<dd>get real, effective and saved group IDs and report errors</dd> 
<dt><i>explain_getresuid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getresuid/">getresuid</a></i>(2) errors</dd> 
<dt><i>explain_getresuid_or_die</i>(3)</dt> 
<dd>get real, effective and saved user IDs and report errors</dd> 
<dt><i>explain_getrlimit</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></i>(2) errors</dd> 
<dt><i>explain_getrlimit_or_die</i>(3)</dt> 
<dd>get resource limits and report errors</dd> 
<dt><i>explain_getrusage</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getrusage/">getrusage</a></i>(2) errors</dd> 
<dt><i>explain_getrusage_or_die</i>(3)</dt> 
<dd>get resource usage and report errors</dd> 
<dt><i>explain_getsockname</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getsockname/">getsockname</a></i>(2) errors</dd> 
<dt><i>explain_getsockname_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/2-getsockname/">getsockname</a></i>(2) and report errors</dd> 
<dt><i>explain_getsockopt</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) errors</dd> 
<dt><i>explain_getsockopt_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) and report errors</dd> 
<dt><i>explain_gettimeofday</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></i>(2) errors</dd> 
<dt><i>explain_gettimeofday_or_die</i>(3)</dt> 
<dd>get time and report errors</dd> 
<dt><i>explain_getw</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-getw/">getw</a></i>(3) errors</dd> 
<dt><i>explain_getw_or_die</i>(3)</dt> 
<dd>input a word (int) and report errors</dd> 
<dt><i>explain_iconv</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) errors</dd> 
<dt><i>explain_iconv_or_die</i>(3)</dt> 
<dd>perform character set conversion and report errors</dd> 
<dt><i>explain_iconv_close</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-iconv_close/">iconv_close</a></i>(3) errors</dd> 
<dt><i>explain_iconv_close_or_die</i>(3)</dt> 
<dd>deallocate descriptor for character set conversion and report errors</dd> 
<dt><i>explain_iconv_open</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></i>(3) errors</dd> 
<dt><i>explain_iconv_open_or_die</i>(3)</dt> 
<dd>allocate descriptor for character set conversion and report errors</dd> 
<dt><i>explain_ioctl</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) errors</dd> 
<dt><i>explain_ioctl_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) and report errors</dd> 
<dt><i>explain_kill</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-kill/">kill</a></i>(2) errors</dd> 
<dt><i>explain_kill_or_die</i>(3)</dt> 
<dd>send signal to a process and report errors</dd> 
<dt><i>explain_lchmod</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-lchmod/">lchmod</a></i>(2) errors</dd> 
<dt><i>explain_lchmod_or_die</i>(3)</dt> 
<dd>change permissions of a file and report errors</dd> 
<dt><i>explain_lchown</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-lchown/">lchown</a></i>(2) errors</dd> 
<dt><i>explain_lchown_or_die</i>(3)</dt> 
<dd>change ownership of a file and report errors</dd> 
<dt><i>explain_lchownat</i>(3)</dt> 
<dd>Explain <i>lchownat</i>(2) errors</dd> 
<dt><i>explain_lchownat_or_die</i>(3)</dt> 
<dd>Execute <i>lchownat</i>(2) and report errors</dd> 
<dt><i>explain_link</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-link/">link</a></i>(2) errors</dd> 
<dt><i>explain_link_or_die</i>(3)</dt> 
<dd>make a new name for a file and report errors</dd> 
<dt><i>explain_linkat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-linkat/">linkat</a></i>(2) errors</dd> 
<dt><i>explain_linkat_or_die</i>(3)</dt> 
<dd>create a file link relative to directory file descriptors and report errors</dd> 
<dt><i>explain_listen</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-listen/">listen</a></i>(2) errors</dd> 
<dt><i>explain_listen_or_die</i>(3)</dt> 
<dd>listen for connections on a socket and report errors</dd> 
<dt><i>explain_lseek</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-lseek/">lseek</a></i>(2) errors</dd> 
<dt><i>explain_lseek_or_die</i>(3)</dt> 
<dd>reposition file offset and report errors</dd> 
<dt><i>explain_lstat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-lstat/">lstat</a></i>(2) errors</dd> 
<dt><i>explain_lstat_or_die</i>(3)</dt> 
<dd>get file status and report errors</dd> 
<dt><i>explain_lutimes</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-lutimes/">lutimes</a></i>(3) errors</dd> 
<dt><i>explain_lutimes_or_die</i>(3)</dt> 
<dd>modify file timestamps and report errors</dd> 
<dt><i>explain_malloc</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) errors</dd> 
<dt><i>explain_malloc_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) and report errors</dd> 
<dt><i>explain_mkdir</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-mkdir/">mkdir</a></i>(2) errors</dd> 
<dt><i>explain_mkdir_or_die</i>(3)</dt> 
<dd>create directory and report errors</dd> 
<dt><i>explain_mkdtemp</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-mkdtemp/">mkdtemp</a></i>(3) errors</dd> 
<dt><i>explain_mkdtemp_or_die</i>(3)</dt> 
<dd>create a unique temporary directory and report errors</dd> 
<dt><i>explain_mknod</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-mknod/">mknod</a></i>(2) errors</dd> 
<dt><i>explain_mknod_or_die</i>(3)</dt> 
<dd>create a special or ordinary file and report errors</dd> 
<dt><i>explain_mkostemp</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-mkostemp/">mkostemp</a></i>(3) errors</dd> 
<dt><i>explain_mkostemp_or_die</i>(3)</dt> 
<dd>create a unique temporary file and report errors</dd> 
<dt><i>explain_mkstemp</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></i>(3) errors</dd> 
<dt><i>explain_mkstemp_or_die</i>(3)</dt> 
<dd>create a unique temporary file and report errors</dd> 
<dt><i>explain_mktemp</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-mktemp/">mktemp</a></i>(3) errors</dd> 
<dt><i>explain_mktemp_or_die</i>(3)</dt> 
<dd>make a unique temporary filename and report errors</dd> 
<dt><i>explain_mmap</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) errors</dd> 
<dt><i>explain_mmap_or_die</i>(3)</dt> 
<dd>map file or device into memory and report errors</dd> 
<dt><i>explain_mount</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-mount/">mount</a></i>(2) errors</dd> 
<dt><i>explain_mount_or_die</i>(3)</dt> 
<dd>mount file system and report errors</dd> 
<dt><i>explain_munmap</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-munmap/">munmap</a></i>(2) errors</dd> 
<dt><i>explain_munmap_or_die</i>(3)</dt> 
<dd>unmap a file or device from memory and report errors</dd> 
<dt><i>explain_nanosleep</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></i>(2) errors</dd> 
<dt><i>explain_nanosleep_or_die</i>(3)</dt> 
<dd>high‐resolution sleep and report errors</dd> 
<dt><i>explain_nice</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-nice/">nice</a></i>(2) errors</dd> 
<dt><i>explain_nice_or_die</i>(3)</dt> 
<dd>change process priority and report errors</dd> 
<dt><i>explain_open</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-open/">open</a></i>(2) errors</dd> 
<dt><i>explain_open_or_die</i>(3)</dt> 
<dd>open files and report errors</dd> 
<dt><i>explain_openat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-openat/">openat</a></i>(2) errors</dd> 
<dt><i>explain_openat_or_die</i>(3)</dt> 
<dd>open a file relative to a directory file descriptor and report errors</dd> 
<dt><i>explain_opendir</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-opendir/">opendir</a></i>(3) errors</dd> 
<dt><i>explain_opendir_or_die</i>(3)</dt> 
<dd>open a directory and report errors</dd> 
<dt><i>explain_pathconf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3) errors</dd> 
<dt><i>explain_pathconf_or_die</i>(3)</dt> 
<dd>get configuration values for files and report errors</dd> 
<dt><i>explain_pclose</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) errors</dd> 
<dt><i>explain_pclose_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) and report errors</dd> 
<dt><i>explain_pipe</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-pipe/">pipe</a></i>(2) errors</dd> 
<dt><i>explain_pipe_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/2-pipe/">pipe</a></i>(2) and report errors</dd> 
<dt><i>explain_pipe2</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-pipe2/">pipe2</a></i>(2) errors</dd> 
<dt><i>explain_pipe2_or_die</i>(3)</dt> 
<dd>create pipe and report errors</dd> 
<dt><i>explain_poll</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-poll/">poll</a></i>(2) errors</dd> 
<dt><i>explain_poll_or_die</i>(3)</dt> 
<dd>wait for some event on a file descriptor and report errors</dd> 
<dt><i>explain_popen</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) errors</dd> 
<dt><i>explain_popen_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3) and report errors</dd> 
<dt><i>explain_pread</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-pread/">pread</a></i>(2) errors</dd> 
<dt><i>explain_pread_or_die</i>(3)</dt> 
<dd>read from a file descriptor at a given offset and report errors</dd> 
<dt><i>explain_printf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3) errors</dd> 
<dt><i>explain_printf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd> 
<dt><i>explain_ptrace</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-ptrace/">ptrace</a></i>(2) errors</dd> 
<dt><i>explain_ptrace_or_die</i>(3)</dt> 
<dd>process trace and report errors</dd> 
<dt><i>explain_putc</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-putc/">putc</a></i>(3) errors</dd> 
<dt><i>explain_putc_or_die</i>(3)</dt> 
<dd>output of characters and report errors</dd> 
<dt><i>explain_putchar</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-putchar/">putchar</a></i>(3) errors</dd> 
<dt><i>explain_putchar_or_die</i>(3)</dt> 
<dd>output of characters and report errors</dd> 
<dt><i>explain_putenv</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-putenv/">putenv</a></i>(3) errors</dd> 
<dt><i>explain_putenv_or_die</i>(3)</dt> 
<dd>change or add an environment variable and report errors</dd> 
<dt><i>explain_puts</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-puts/">puts</a></i>(3) errors</dd> 
<dt><i>explain_puts_or_die</i>(3)</dt> 
<dd>write a string and a trailing newline to stdout and report errors</dd> 
<dt><i>explain_putw</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-putw/">putw</a></i>(3) errors</dd> 
<dt><i>explain_putw_or_die</i>(3)</dt> 
<dd>output a word (int) and report errors</dd> 
<dt><i>explain_pwrite</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) errors</dd> 
<dt><i>explain_pwrite_or_die</i>(3)</dt> 
<dd>write to a file descriptor at a given offset and report errors</dd> 
<dt><i>explain_raise</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-raise/">raise</a></i>(3) errors</dd> 
<dt><i>explain_raise_or_die</i>(3)</dt> 
<dd>send a signal to the caller and report errors</dd> 
<dt><i>explain_read</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-read/">read</a></i>(2) errors</dd> 
<dt><i>explain_read_or_die</i>(3)</dt> 
<dd>read from a file descriptor and report errors</dd> 
<dt><i>explain_readdir</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3) errors</dd> 
<dt><i>explain_readdir_or_die</i>(3)</dt> 
<dd>read a directory and report errors</dd> 
<dt><i>explain_readlink</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-readlink/">readlink</a></i>(2) errors</dd> 
<dt><i>explain_readlink_or_die</i>(3)</dt> 
<dd>read value of a symbolic link and report errors</dd> 
<dt><i>explain_readv</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-readv/">readv</a></i>(2) errors</dd> 
<dt><i>explain_readv_or_die</i>(3)</dt> 
<dd>read data into multiple buffers and report errors</dd> 
<dt><i>explain_realloc</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-realloc/">realloc</a></i>(3) errors</dd> 
<dt><i>explain_realloc_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/3-realloc/">realloc</a></i>(3) and report errors</dd> 
<dt><i>explain_realpath</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-realpath/">realpath</a></i>(3) errors</dd> 
<dt><i>explain_realpath_or_die</i>(3)</dt> 
<dd>return the canonicalized absolute pathname and report errors</dd> 
<dt><i>explain_rename</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) errors</dd> 
<dt><i>explain_rename_or_die</i>(3)</dt> 
<dd>change the name or location of a file and report errors</dd> 
<dt><i>explain_rmdir</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-rmdir/">rmdir</a></i>(2) errors</dd> 
<dt><i>explain_rmdir_or_die</i>(3)</dt> 
<dd>delete a directory and report errors</dd> 
<dt><i>explain_select</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-select/">select</a></i>(2) errors</dd> 
<dt><i>explain_select_or_die</i>(3)</dt> 
<dd>execute <i><a href="/docs/linux/man/2-select/">select</a></i>(2) and report errors</dd> 
<dt><i>explain_setbuf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-setbuf/">setbuf</a></i>(3) errors</dd> 
<dt><i>explain_setbuffer</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-setbuffer/">setbuffer</a></i>(3) errors</dd> 
<dt><i>explain_setbuffer_or_die</i>(3)</dt> 
<dd>stream buffering operations and report errors</dd> 
<dt><i>explain_setbuf_or_die</i>(3)</dt> 
<dd>set stream buffer and report errors</dd> 
<dt><i>explain_setdomainname</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setdomainname/">setdomainname</a></i>(2) errors</dd> 
<dt><i>explain_setdomainname_or_die</i>(3)</dt> 
<dd>set domain name and report errors</dd> 
<dt><i>explain_setenv</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-setenv/">setenv</a></i>(3) errors</dd> 
<dt><i>explain_setenv_or_die</i>(3)</dt> 
<dd>change or add an environment variable and report errors</dd> 
<dt><i>explain_setgid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setgid/">setgid</a></i>(2) errors</dd> 
<dt><i>explain_setgid_or_die</i>(3)</dt> 
<dd>set group identity and report errors</dd> 
<dt><i>explain_setgrent</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-setgrent/">setgrent</a></i>(3) errors</dd> 
<dt><i>explain_setgrent_or_die</i>(3)</dt> 
<dd>rewind to the start of the group database and report errors</dd> 
<dt><i>explain_setgroups</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setgroups/">setgroups</a></i>(2) errors</dd> 
<dt><i>explain_setgroups_or_die</i>(3)</dt> 
<dd>get list of supplementary group IDs and report errors</dd> 
<dt><i>explain_sethostname</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-sethostname/">sethostname</a></i>(2) errors</dd> 
<dt><i>explain_sethostname_or_die</i>(3)</dt> 
<dd>set hostname and report errors</dd> 
<dt><i>explain_setlinebuf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-setlinebuf/">setlinebuf</a></i>(3) errors</dd> 
<dt><i>explain_setlinebuf_or_die</i>(3)</dt> 
<dd>stream buffering operations and report errors</dd> 
<dt><i>explain_setpgid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setpgid/">setpgid</a></i>(2) errors</dd> 
<dt><i>explain_setpgid_or_die</i>(3)</dt> 
<dd>set process group and report errors</dd> 
<dt><i>explain_setpgrp</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setpgrp/">setpgrp</a></i>(2) errors</dd> 
<dt><i>explain_setpgrp_or_die</i>(3)</dt> 
<dd>set process group and report errors</dd> 
<dt><i>explain_setpriority</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setpriority/">setpriority</a></i>(2) errors</dd> 
<dt><i>explain_setpriority_or_die</i>(3)</dt> 
<dd>set program scheduling priority and report errors</dd> 
<dt><i>explain_setregid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setregid/">setregid</a></i>(2) errors</dd> 
<dt><i>explain_setregid_or_die</i>(3)</dt> 
<dd>set real and/or effective group ID and report errors</dd> 
<dt><i>explain_setreuid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setreuid/">setreuid</a></i>(2) errors</dd> 
<dt><i>explain_setreuid_or_die</i>(3)</dt> 
<dd>set the real and effective user ID and report errors</dd> 
<dt><i>explain_setresgid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setresgid/">setresgid</a></i>(2) errors</dd> 
<dt><i>explain_setresgid_or_die</i>(3)</dt> 
<dd>set real, effective and saved group ID and report errors</dd> 
<dt><i>explain_setresuid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setresuid/">setresuid</a></i>(2) errors</dd> 
<dt><i>explain_setresuid_or_die</i>(3)</dt> 
<dd>set real, effective and saved user ID and report errors</dd> 
<dt><i>explain_setreuid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setreuid/">setreuid</a></i>(2) errors</dd> 
<dt><i>explain_setreuid_or_die</i>(3)</dt> 
<dd>set real and/or effective user ID and report errors</dd> 
<dt><i>explain_setsid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setsid/">setsid</a></i>(2) errors</dd> 
<dt><i>explain_setsid_or_die</i>(3)</dt> 
<dd>creates a session and sets the process group ID and report errors</dd> 
<dt><i>explain_setsockopt</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></i>(2) errors</dd> 
<dt><i>explain_setsockopt_or_die</i>(3)</dt> 
<dd>execute <i><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></i>(2) and report errors</dd> 
<dt><i>explain_settimeofday</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></i>(2) errors</dd> 
<dt><i>explain_settimeofday_or_die</i>(3)</dt> 
<dd>sets system time and report errors</dd> 
<dt><i>explain_setuid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-setuid/">setuid</a></i>(2) errors</dd> 
<dt><i>explain_setuid_or_die</i>(3)</dt> 
<dd>set user identity and report errors</dd> 
<dt><i>explain_setvbuf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) errors</dd> 
<dt><i>explain_setvbuf_or_die</i>(3)</dt> 
<dd>stream buffering operations and report errors</dd> 
<dt><i>explain_shmat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-shmat/">shmat</a></i>(2) errors</dd> 
<dt><i>explain_shmat_or_die</i>(3)</dt> 
<dd>shared memory attach and report errors</dd> 
<dt><i>explain_shmctl</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-shmctl/">shmctl</a></i>(2) errors</dd> 
<dt><i>explain_shmctl_or_die</i>(3)</dt> 
<dd>shared memory control and report errors</dd> 
<dt><i>explain_signalfd</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-signalfd/">signalfd</a></i>(2) errors</dd> 
<dt><i>explain_signalfd_or_die</i>(3)</dt> 
<dd>create a file descriptor for accepting signals and report errors</dd> 
<dt><i>explain_sleep</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-sleep/">sleep</a></i>(3) errors</dd> 
<dt><i>explain_sleep_or_die</i>(3)</dt> 
<dd>Sleep for the specified number of seconds and report errors</dd> 
<dt><i>explain_socket</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-socket/">socket</a></i>(2) errors</dd> 
<dt><i>explain_socket_or_die</i>(3)</dt> 
<dd>create an endpoint for communication and report errors</dd> 
<dt><i>explain_socketpair</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-socketpair/">socketpair</a></i>(2) errors</dd> 
<dt><i>explain_socketpair_or_die</i>(3)</dt> 
<dd>create a pair of connected sockets and report errors</dd> 
<dt><i>explain_sprintf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-sprintf/">sprintf</a></i>(3) errors</dd> 
<dt><i>explain_sprintf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd> 
<dt><i>explain_stat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-stat/">stat</a></i>(2) errors</dd> 
<dt><i>explain_statfs</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-statfs/">statfs</a></i>(2) errors</dd> 
<dt><i>explain_statfs_or_die</i>(3)</dt> 
<dd>get file system statistics and report errors</dd> 
<dt><i>explain_statvfs</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-statvfs/">statvfs</a></i>(2) errors</dd> 
<dt><i>explain_statvfs_or_die</i>(3)</dt> 
<dd>get file system statistics and report errors</dd> 
<dt><i>explain_stime</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-stime/">stime</a></i>(2) errors</dd> 
<dt><i>explain_stime_or_die</i>(3)</dt> 
<dd>set system time and report errors</dd> 
<dt><i>explain_strcoll</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strcoll/">strcoll</a></i>(3) errors</dd> 
<dt><i>explain_strcoll_or_die</i>(3)</dt> 
<dd>compare two strings using the current locale and report errors</dd> 
<dt><i>explain_strdup</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strdup/">strdup</a></i>(3) errors</dd> 
<dt><i>explain_strdup_or_die</i>(3)</dt> 
<dd>duplicate a string and report errors</dd> 
<dt><i>explain_strndup</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strndup/">strndup</a></i>(3) errors</dd> 
<dt><i>explain_strndup_or_die</i>(3)</dt> 
<dd>duplicate a string and report errors</dd> 
<dt><i>explain_strtod</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strtod/">strtod</a></i>(3) errors</dd> 
<dt><i>explain_strtod_or_die</i>(3)</dt> 
<dd>convert string to floating‐point number and report errors</dd> 
<dt><i>explain_strtof</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strtof/">strtof</a></i>(3) errors</dd> 
<dt><i>explain_strtof_or_die</i>(3)</dt> 
<dd>convert string to floating‐point number and report errors</dd> 
<dt><i>explain_strtol</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strtol/">strtol</a></i>(3) errors</dd> 
<dt><i>explain_strtol_or_die</i>(3)</dt> 
<dd>convert a string to a long integer and report errors</dd> 
<dt><i>explain_strtold</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strtold/">strtold</a></i>(3) errors</dd> 
<dt><i>explain_strtold_or_die</i>(3)</dt> 
<dd>convert string to floating‐point number and report errors</dd> 
<dt><i>explain_strtoll</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strtoll/">strtoll</a></i>(3) errors</dd> 
<dt><i>explain_strtoll_or_die</i>(3)</dt> 
<dd>convert a string to a long long integer and report errors</dd> 
<dt><i>explain_strtoul</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strtoul/">strtoul</a></i>(3) errors</dd> 
<dt><i>explain_strtoul_or_die</i>(3)</dt> 
<dd>convert a string to a long long integer and report errors</dd> 
<dt><i>explain_strtoull</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-strtoull/">strtoull</a></i>(3) errors</dd> 
<dt><i>explain_strtoull_or_die</i>(3)</dt> 
<dd>convert a string to an unsigned long long integer and report errors</dd> 
<dt><i>explain_symlink</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-symlink/">symlink</a></i>(2) errors</dd> 
<dt><i>explain_symlink_or_die</i>(3)</dt> 
<dd>make a new name for a file and report errors</dd> 
<dt><i>explain_system</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-system/">system</a></i>(3) errors</dd> 
<dt><i>explain_system_or_die</i>(3)</dt> 
<dd>execute a shell command and report errors</dd> 
<dt><i>explain_tcdrain</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-tcdrain/">tcdrain</a></i>(3) errors</dd> 
<dt><i>explain_tcdrain_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/3-tcdrain/">tcdrain</a></i>(3) and report errors</dd> 
<dt><i>explain_tcflow</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) errors</dd> 
<dt><i>explain_tcflow_or_die</i>(3)</dt> 
<dd>Execute <i><a href="/docs/linux/man/3-tcflow/">tcflow</a></i>(3) and report errors</dd> 
<dt><i>explain_tcflush</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-tcflush/">tcflush</a></i>(3) errors</dd> 
<dt><i>explain_tcflush_or_die</i>(3)</dt> 
<dd>discard terminal data and report errors</dd> 
<dt><i>explain_tcgetattr</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-tcgetattr/">tcgetattr</a></i>(3) errors</dd> 
<dt><i>explain_tcgetattr_or_die</i>(3)</dt> 
<dd>get terminal parameters and report errors</dd> 
<dt><i>explain_tcsendbreak</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-tcsendbreak/">tcsendbreak</a></i>(3) errors</dd> 
<dt><i>explain_tcsendbreak_or_die</i>(3)</dt> 
<dd>send terminal line break and report errors</dd> 
<dt><i>explain_tcsetattr</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-tcsetattr/">tcsetattr</a></i>(3) errors</dd> 
<dt><i>explain_tcsetattr_or_die</i>(3)</dt> 
<dd>set terminal attributes and report errors</dd> 
<dt><i>explain_telldir</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-telldir/">telldir</a></i>(3) errors</dd> 
<dt><i>explain_telldir_or_die</i>(3)</dt> 
<dd>return current location in directory stream and report errors</dd> 
<dt><i>explain_tempnam</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-tempnam/">tempnam</a></i>(3) errors</dd> 
<dt><i>explain_tempnam_or_die</i>(3)</dt> 
<dd>create a name for a temporary file and report errors</dd> 
<dt><i>explain_time</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-time/">time</a></i>(2) errors</dd> 
<dt><i>explain_time_or_die</i>(3)</dt> 
<dd>get time in seconds and report errors</dd> 
<dt><i>explain_timerfd_create</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></i>(2) errors</dd> 
<dt><i>explain_timerfd_create_or_die</i>(3)</dt> 
<dd>timers that notify via file descriptors and report errors</dd> 
<dt><i>explain_tmpfile</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></i>(3) errors</dd> 
<dt><i>explain_tmpfile_or_die</i>(3)</dt> 
<dd>create a temporary file and report errors</dd> 
<dt><i>explain_tmpnam</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></i>(3) errors</dd> 
<dt><i>explain_tmpnam_or_die</i>(3)</dt> 
<dd>create a name for a temporary file and report errors</dd> 
<dt><i>explain_truncate</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-truncate/">truncate</a></i>(2) errors</dd> 
<dt><i>explain_truncate_or_die</i>(3)</dt> 
<dd>truncate a file to a specified length and report errors</dd> 
<dt><i>explain_usleep</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-usleep/">usleep</a></i>(3) errors</dd> 
<dt><i>explain_usleep_or_die</i>(3)</dt> 
<dd>suspend execution for microsecond intervals and report errors</dd> 
<dt><i>explain_uname</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-uname/">uname</a></i>(2) errors</dd> 
<dt><i>explain_uname_or_die</i>(3)</dt> 
<dd>get name and information about current kernel and report errors</dd> 
<dt><i>explain_ungetc</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-ungetc/">ungetc</a></i>(3) errors</dd> 
<dt><i>explain_ungetc_or_die</i>(3)</dt> 
<dd>push a character back to a stream and report errors</dd> 
<dt><i>explain_unlink</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-unlink/">unlink</a></i>(2) errors</dd> 
<dt><i>explain_unlink_or_die</i>(3)</dt> 
<dd>delete a file and report errors</dd> 
<dt><i>explain_unsetenv</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-unsetenv/">unsetenv</a></i>(3) errors</dd> 
<dt><i>explain_unsetenv_or_die</i>(3)</dt> 
<dd>remove an environment variable and report errors</dd> 
<dt><i>explain_ustat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-ustat/">ustat</a></i>(2) errors</dd> 
<dt><i>explain_ustat_or_die</i>(3)</dt> 
<dd>get file system statistics and report errors</dd> 
<dt><i>explain_utime</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-utime/">utime</a></i>(2) errors</dd> 
<dt><i>explain_utime_or_die</i>(3)</dt> 
<dd>change file last access and modification times and report errors</dd> 
<dt><i>explain_utimens</i>(3)</dt> 
<dd>Explain <i>utimens</i>(2) errors</dd> 
<dt><i>explain_utimens_or_die</i>(3)</dt> 
<dd>change file last access and modification times and report errors</dd> 
<dt><i>explain_utimensat</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-utimensat/">utimensat</a></i>(2) errors</dd> 
<dt><i>explain_utimensat_or_die</i>(3)</dt> 
<dd>change file timestamps with nanosecond precision and report errors</dd> 
<dt><i>explain_utimes</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-utimes/">utimes</a></i>(2) errors</dd> 
<dt><i>explain_utimes_or_die</i>(3)</dt> 
<dd>change file last access and modification times and report errors</dd> 
<dt><i>explain_vasprintf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-vasprintf/">vasprintf</a></i>(3) errors</dd> 
<dt><i>explain_vasprintf_or_die</i>(3)</dt> 
<dd>print to allocated string and report errors</dd> 
<dt><i>explain_vfork</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-vfork/">vfork</a></i>(2) errors</dd> 
<dt><i>explain_vfork_or_die</i>(3)</dt> 
<dd>create a child process and block parent and report errors</dd> 
<dt><i>explain_vfprintf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-vfprintf/">vfprintf</a></i>(3) errors</dd> 
<dt><i>explain_vfprintf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd> 
<dt><i>explain_vprintf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-vprintf/">vprintf</a></i>(3) errors</dd> 
<dt><i>explain_vprintf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd> 
<dt><i>explain_vsnprintf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></i>(3) errors</dd> 
<dt><i>explain_vsnprintf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd> 
<dt><i>explain_snprintf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-snprintf/">snprintf</a></i>(3) errors</dd> 
<dt><i>explain_snprintf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd> 
<dt><i>explain_vsprintf</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/3-vsprintf/">vsprintf</a></i>(3) errors</dd> 
<dt><i>explain_vsprintf_or_die</i>(3)</dt> 
<dd>formatted output conversion and report errors</dd> 
<dt><i>explain_wait</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-wait/">wait</a></i>(2) errors</dd> 
<dt><i>explain_wait_or_die</i>(3)</dt> 
<dd>wait for process to change state and report errors</dd> 
<dt><i>explain_wait3</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-wait3/">wait3</a></i>(2) errors</dd> 
<dt><i>explain_wait3_or_die</i>(3)</dt> 
<dd>wait for process to change state and report errors</dd> 
<dt><i>explain_wait4</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-wait4/">wait4</a></i>(2) errors</dd> 
<dt><i>explain_wait4_or_die</i>(3)</dt> 
<dd>wait for process to change state and report errors</dd> 
<dt><i>explain_waitpid</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-waitpid/">waitpid</a></i>(2) errors</dd> 
<dt><i>explain_waitpid_or_die</i>(3)</dt> 
<dd>wait for process to change state and report errors</dd> 
<dt><i>explain_write</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-write/">write</a></i>(2) errors</dd> 
<dt><i>explain_write_or_die</i>(3)</dt> 
<dd>write to a file descriptor and report errors</dd> 
<dt><i>explain_writev</i>(3)</dt> 
<dd>Explain <i><a href="/docs/linux/man/2-writev/">writev</a></i>(2) errors</dd> 
<dt><i>explain_writev_or_die</i>(3)</dt> 
<dd>write data from multiple buffers and report errors</dd>
</dl>
<p>There are plans for additional coverage. This list is expected to expand in later releases of this library.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-errno/">errno</a></i>(3)</dt> 
<dd>number of last error</dd> 
<dt><i><a href="/docs/linux/man/3-perror/">perror</a></i>(3)</dt> 
<dd>print a system error message</dd> 
<dt><i><a href="/docs/linux/man/3-strerror/">strerror</a></i>(3)</dt> 
<dd>return string describing error number</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>

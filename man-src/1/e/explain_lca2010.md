---
title: "explain_lca2010(1)"
name: "explain_lca2010"
section: "1"
letter: "e"
url: "/docs/linux/man/1-explain_lca2010/"
description: "explain_lca2010 – No medium found: when it's time to stop trying to read strerror(3)'s mind."
---

<p>explain_lca2010 – No medium found: when it's time to stop trying to read <i><a href="/docs/linux/man/3-strerror/">strerror</a></i>(3)'s mind.</p> <h2>MOTIVATION</h2>
<p>The idea for libexplain occurred to me back in the early 1980s. Whenever a system call returns an error, the kernel knows exactly what went wrong... and compresses this into less that 8 bits of <i>errno</i>. User space has access to the same data as the kernel, it should be possible for user space to figure out exactly what happened to provoke the error return, and use this to write good error messages.</p>
<p>Could it be that simple?</p> <h3>Error messages as finesse</h3>
<p>Good error messages are often those “one percent” tasks that get dropped when schedule pressure squeezes your project. However, a good error message can make a huge, disproportionate improvement to the user experience, when the user wanders into scarey unknown territory not usually encountered. This is no easy task.</p>
<p>As a larval programmer, the author didn't see the problem with (completely accurate) error messages like this one:</p>
 <pre>floating exception (core dumped)</pre> <p>until the alternative non‐programmer interpretation was pointed out. But that isn't the only thing wrong with Unix error messages. How often do you see error messages like:</p>
 <pre>$ <b>./stupid</b>
can't open file
$</pre> <p>There are two options for a developer at this point:</p>
<dl> 
<dt>1.</dt> 
<dd>you can run a debugger, such as <i><a href="/docs/linux/man/1-gdb/">gdb</a></i>(1), or</dd> 
<dt>2.</dt> 
<dd>you can use <i><a href="/docs/linux/man/1-strace/">strace</a></i>(1) or <i>truss</i>(1) to look inside.</dd> 
<dt>•</dt> 
<dd>Remember that your users may not even have access to these tools, let alone the ability to use them. (It's a very long time since <i>Unix beginner</i> meant “has only written <i>one</i> device driver”.)</dd>
</dl>
<p>In this example, however, using <i><a href="/docs/linux/man/1-strace/">strace</a></i>(1) reveals</p>
 <pre>$ <b>strace -e trace=open ./stupid</b>
open(&quot;some/file&quot;, O_RDONLY) = -1 ENOENT (No such file or directory)
can't open file
$</pre> <p>This is considerably more information than the error message provides. Typically, the stupid source code looks like this</p>
 <pre>int fd = open(&quot;<i>some/thing</i>&quot;, O_RDONLY);
if (fd &lt; 0)
{
    fprintf(stderr, &quot;can't open file\n&quot;);
    exit(1);
}</pre> <p>The user isn't told <i>which</i> file, and also fails to tell the user <i>which</i> error. Was the file even there? Was there a permissions problem? It does tell you it was trying to open a file, but that was probably by accident.</p>
<p>Grab your clue stick and go beat the larval programmer with it. Tell him about <i><a href="/docs/linux/man/3-perror/">perror</a></i>(3). The next time you use the program you see a different error message:</p>
 <pre>$ <b>./stupid</b>
open: No such file or directory
$</pre> <p>Progress, but not what we expected. How can the user fix the problem if the error message doesn't tell him what the problem was? Looking at the source, we see</p>
 <pre>int fd = open(&quot;<i>some/thing</i>&quot;, O_RDONLY);
if (fd &lt; 0)
{
    perror(&quot;open&quot;);
    exit(1);
}</pre> <p>Time for another run with the clue stick. This time, the error message takes one step forward and one step back:</p>
 <pre>$ <b>./stupid</b>
<i>some/thing</i>: No such file or directory
$</pre> <p>Now we know the file it was trying to open, but are no longer informed that it was <i><a href="/docs/linux/man/2-open/">open</a></i>(2) that failed. In this case it is probably not significant, but it can be significant for other system calls. It could have been <i><a href="/docs/linux/man/2-creat/">creat</a></i>(2) instead, an operation implying that different permissions are necessary.</p>
 <pre>const char *filename = &quot;<i>some/thing</i>&quot;;
int fd = open(filename, O_RDONLY);
if (fd &lt; 0)
{
    perror(filename);
    exit(1);
}</pre> <p>The above example code is unfortunately typical of non‐larval programmers as well. Time to tell our padawan learner about the <i><a href="/docs/linux/man/3-strerror/">strerror</a></i>(3) system call.</p>
 <pre>$ <b>./stupid</b>
open <i>some/thing</i>: No such file or directory
$</pre> <p>This maximizes the information that can be presented to the user. The code looks like this:</p>
 <pre>const char *filename = &quot;<i>some/thing</i>&quot;;
int fd = open(filename, O_RDONLY);
if (fd &lt; 0)
{
    fprintf(stderr, &quot;open %s: %s\n&quot;, filename, strerror(errno));
    exit(1);
}</pre> <p>Now we have the system call, the filename, and the error string. This contains all the information that <i><a href="/docs/linux/man/1-strace/">strace</a></i>(1) printed. That's as good as it gets.</p>
<p>Or is it?</p> <h3>Limitations of perror and strerror</h3>
<p>The problem the author saw, back in the 1980s, was that the error message is incomplete. Does “no such file or directory” refer to the “<i>some</i>” directory, or to the “<i>thing</i>” file in the “<i>some</i>” directory?</p>
<p>A quick look at the man page for <i><a href="/docs/linux/man/3-strerror/">strerror</a></i>(3) is telling:</p>

<p>strerror - return string describing error number</p>
<p>Note well: it is describing the error <i>number</i>, not the error.</p>
<p>On the other hand, the kernel <i>knows</i> what the error was. There was a specific point in the kernel code, caused by a specific condition, where the kernel code branched and said “no”. Could a user‐space program figure out the specific condition and write a better error message?</p>
<p>However, the problem goes deeper. What if the problem occurs during the <i><a href="/docs/linux/man/2-read/">read</a></i>(2) system call, rather than the <i><a href="/docs/linux/man/2-open/">open</a></i>(2) call? It is simple for the error message associated with <i><a href="/docs/linux/man/2-open/">open</a></i>(2) to include the file name, it's right there. But to be able to include a file name in the error associated with the <i><a href="/docs/linux/man/2-read/">read</a></i>(2) system call, you have to pass the file name all the way down the call stack, as well as the file descriptor.</p>
<p>And here is the bit that grates: the kernel already knows what file name the file descriptor is associated with. Why should a programmer have to pass redundant data all the way down the call stack just to improve an error message that may never be issued? In reality, many programmers don't bother, and the resulting error messages are the worse for it.</p>
<p>But that was the 1980s, on a PDP11, with limited resources and no shared libraries. Back then, no flavor of Unix included /proc even in rudimentary form, and the <i>lsof</i>(1) program was over a decade away. So the idea was shelved as impractical.</p> <h3>Level Infinity Support</h3>
<p>Imagine that you are level infinity support. Your job description says that you never <i>ever</i> have to talk to users. Why, then, is there still a constant stream of people wanting you, the local Unix guru, to decipher yet another error message?</p>
<p>Strangely, 25 years later, despite a simple permissions system, implemented with complete consistency, most Unix users still have no idea how to decode “No such file or directory”, or any of the other cryptic error messages they see every day. Or, at least, cryptic to them.</p>
<p>Wouldn't it be nice if first level tech support didn't need error messages deciphered? Wouldn't it be nice to have error messages that users could understand without calling tech support?</p>
<p>These days /proc on Linux is more than able to provide the information necessary to decode the vast majority of error messages, and point the user to the proximate cause of their problem. On systems with a limited /proc implementation, the <i>lsof</i>(1) command can fill in many of the gaps.</p>
<p>In 2008, the stream of translation requests happened to the author way too often. It was time to re‐examine that 25 year old idea, and libexplain is the result.</p> <h2>USING THE LIBRARY</h2>
<p>The interface to the library tries to be consistent, where possible. Let's start with an example using <i><a href="/docs/linux/man/3-strerror/">strerror</a></i>(3):</p>
 <pre>if (rename(old_path, new_path) &lt; 0)
{
    fprintf(stderr, &quot;rename %s %s: %s\n&quot;, old_path, new_path,
        strerror(errno));
    exit(1);
}</pre> <p>The idea behind libexplain is to provide a <i><a href="/docs/linux/man/3-strerror/">strerror</a></i>(3) equivalent for <b>each</b> system call, tailored specifically to that system call, so that it can provide a more detailed error message, containing much of the information you see under the “ERRORS” heading of section 2 and 3 <i>man</i> pages, supplemented with information about actual conditions, actual argument values, and system limits.</p> <h3>The Simple Case</h3>
<p>The <i><a href="/docs/linux/man/3-strerror/">strerror</a></i>(3) replacement:</p>
 <pre>if (rename(old_path, new_path) &lt; 0)
{
    fprintf(stderr, &quot;%s\n&quot;, explain_rename(old_path, new_path));
    exit(1);
}</pre>  <h3>The Errno Case</h3>
<p>It is also possible to pass an explicit <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) value, if you must first do some processing that would disturb <i>errno</i>, such as error recovery:</p>
 <pre>if (rename(old_path, new_path &lt; 0))
{
    int old_errno = errno;
    ...<i>code that disturbs errno</i>...
    fprintf(stderr, &quot;%s\n&quot;, explain_errno_rename(old_errno,
        old_path, new_path));
    exit(1);
}</pre>  <h3>The Multi‐thread Cases</h3>
<p>Some applications are multi‐threaded, and thus are unable to share libexplain's internal buffer. You can supply your own buffer using</p>
 <pre>if (unlink(pathname))
{
    char message[3000];
    explain_message_unlink(message, sizeof(message), pathname);
    error_dialog(message);
    return -1;
}</pre> <p>And for completeness, both <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) and thread‐safe:</p>
 <pre>ssize_t nbytes = read(fd, data, sizeof(data));
if (nbytes &lt; 0)
{
    char message[3000];
    int old_errno = errno;
    ...<i>error recovery</i>...
    explain_message_errno_read(message, sizeof(message),
        old_errno, fd, data, sizeof(data));
    error_dialog(message);
    return -1;
}</pre> 
<p>These are replacements for <i><a href="/docs/linux/man/3-strerror_r/">strerror_r</a></i>(3), on systems that have it.</p> <h3>Interface Sugar</h3>
<p>A set of functions added as convenience functions, to woo programmers to use the libexplain library, turn out to be the author's most commonly used libexplain functions in command line programs:</p>
 <pre>int fd = explain_creat_or_die(filename, 0666);</pre> <p>This function attempts to create a new file. If it can't, it prints an error message and exits with EXIT_FAILURE. If there is no error, it returns the new file descriptor.</p>
<p>A related function:</p>
 <pre>int fd = explain_creat_on_error(filename, 0666);</pre> <p>will print the error message on failure, but also returns the original error result, and <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) is unmolested, as well.</p> <h3>All the other system calls</h3>
<p>In general, every system call has its own include file</p>
 <pre>#include &lt;libexplain/<i>name</i>.h&gt;</pre> <p>that defines function prototypes for six functions:</p>
<dl> 
<dt>•</dt> 
<dd>explain_<i>name</i>,</dd> 
<dt>•</dt> 
<dd>explain_errno_<i>name</i>,</dd> 
<dt>•</dt> 
<dd>explain_message_<i>name</i>,</dd> 
<dt>•</dt> 
<dd>explain_message_errno_<i>name</i>,</dd> 
<dt>•</dt> 
<dd>explain_<i>name</i>_or_die and</dd> 
<dt>•</dt> 
<dd>explain_<i>name</i>_on_error.</dd>
</dl>
<p>Every function prototype has Doxygen documentation, and this documentation <i>is not</i> stripped when the include files are installed.</p>
<p>The <i><a href="/docs/linux/man/2-wait/">wait</a></i>(2) system call (and friends) have some extra variants that also interpret failure to be an exit status that isn't EXIT_SUCCESS. This applies to <i><a href="/docs/linux/man/3-system/">system</a></i>(3) and <i><a href="/docs/linux/man/3-pclose/">pclose</a></i>(3) as well.</p>
<p>Coverage includes 221 system calls and 547 ioctl requests. There are many more system calls yet to implement. System calls that never return, such as <i><a href="/docs/linux/man/2-exit/">exit</a></i>(2), are not present in the library, and will never be. The <i>exec</i> family of system calls <i>are</i> supported, because they return when there is an error.</p> <h3>Cat</h3>
<p>This is what a hypothetical “cat” program could look like, with full error reporting, using libexplain.</p>
 <pre>#include &lt;libexplain/libexplain.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;</pre> <p>There is one include for libexplain, plus the usual suspects. (If you wish to reduce the preprocessor load, you can use the specific &lt;libexplain/<i>name</i>.h&gt; includes.)</p>
 <pre>static void
process(FILE *fp)
{
    for (;;)
    {
        char buffer[4096];
        size_t n = explain_fread_or_die(buffer, 1, sizeof(buffer), fp);
        if (!n)
            break;
        explain_fwrite_or_die(buffer, 1, n, stdout);
    }
}</pre> <p>The <i>process</i> function copies a file stream to the standard output. Should an error occur for either reading or writing, it is reported (and the pathname will be included in the error) and the command exits with EXIT_FAILURE. We don't even worry about tracking the pathnames, or passing them down the call stack.</p>
 <pre>int
main(int argc, char **argv)
{
    for (;;)
    {
        int c = getopt(argc, argv, &quot;o:&quot;);
        if (c == EOF)
            break;
        switch (c)
        {
        case 'o':
            explain_freopen_or_die(optarg, &quot;w&quot;, stdout);
            break;</pre> <p>The fun part of this code is that libexplain can report errors <i>including the pathname</i> even if you <b>don't</b> explicitly re‐open stdout as is done here. We don't even worry about tracking the file name.</p>
 <pre>        default:
            fprintf(stderr, &quot;Usage: %ss [ -o &lt;filename&gt; ] &lt;filename&gt;...\n&quot;,
                argv[0]);
            return EXIT_FAILURE;
        }
    }
    if (optind == argc)
        process(stdin);
    else
    {
        while (optind &lt; argc)
        {
            FILE *fp = explain_fopen_or_die(argv[optind]++, &quot;r&quot;);
            process(fp);
            explain_fclose_or_die(fp);
        }
    }</pre> <p>The standard output will be closed implicitly, but too late for an error report to be issued, so we do that here, just in case the buffered I/O hasn't written anything yet, and there is an ENOSPC error or something.</p>
 <pre>    explain_fflush_or_die(stdout);
    return EXIT_SUCCESS;
}</pre> <p>That's all. Full error reporting, clear code.</p> <h3>Rusty's Scale of Interface Goodness</h3>
<p>For those of you not familiar with it, Rusty Russel's “How Do I Make This Hard to Misuse?” page is a must‐read for API designers. <br/> http://ozlabs.org/~rusty/index.cgi/tech/2008‐03‐30.html</p>
<p><i>10. It's impossible to get wrong.</i></p>
<p>Goals need to be set high, ambitiously high, lest you accomplish them and think you are finished when you are not.</p>
<p>The libexplain library detects bogus pointers and many other bogus system call parameters, and generally tries to avoid segfaults in even the most trying circumstances.</p>
<p>The libexplain library is designed to be thread safe. More real‐world use will likely reveal places this can be improved.</p>
<p>The biggest problem is with the actual function names themselves. Because C does not have name‐spaces, the libexplain library always uses an explain_ name prefix. This is the traditional way of creating a pseudo‐name‐space in order to avoid symbol conflicts. However, it results in some unnatural‐sounding names.</p>
<p><i>9. The compiler or linker won't let you get it wrong.</i></p>
<p>A common mistake is to use explain_open where explain_open_or_die was intended. Fortunately, the compiler will often issue a type error at this point (<i>e.g.</i> can't assign const char * rvalue to an int lvalue).</p>
<p><i>8. The compiler will warn if you get it wrong.</i></p>
<p>If explain_rename is used when explain_rename_or_die was intended, this can cause other problems. GCC has a useful warn_unused_result function attribute, and the libexplain library attaches it to all the explain_<i>name</i> function calls to produce a warning when you make this mistake. Combine this with <i>gcc -Werror</i> to promote this to level 9 goodness.</p>
<p><i>7. The obvious use is (probably) the correct one.</i></p>
<p>The function names have been chosen to convey their meaning, but this is not always successful. While explain_<i>name</i>_or_die and explain_<i>name</i>_on_error are fairly descriptive, the less‐used thread safe variants are harder to decode. The function prototypes help the compiler towards understanding, and the Doxygen comments in the header files help the user towards understanding.</p>
<p><i>6. The name tells you how to use it.</i></p>
<p>It is particularly important to read explain_<i>name</i>_or_die as “explain (<i>name</i> or die)”. Using a consistent explain_ name‐space prefix has some unfortunate side‐effects in the obviousness department, as well.</p>
<p>The order of words in the names also indicate the order of the arguments. The argument lists always <i>end</i> with the same arguments as passed to the system call; <i>all of them</i>. If _errno_ appears in the name, its argument always precedes the system call arguments. If _message_ appears in the name, its two arguments always come first.</p>
<p><i>5. Do it right or it will break at runtime.</i></p>
<p>The libexplain library detects bogus pointers and many other bogus system call parameters, and generally tries to avoid segfaults in even the most trying circumstances. It should never break at runtime, but more real‐world use will no doubt improve this.</p>
<p>Some error messages are aimed at developers and maintainers rather than end users, as this can assist with bug resolution. Not so much “break at runtime” as “be informative at runtime” (after the system call barfs).</p>
<p><i>4. Follow common convention and you'll get it right.</i></p>
<p>Because C does not have name‐spaces, the libexplain library always uses an explain_ name prefix. This is the traditional way of creating a pseudo‐name‐space in order to avoid symbol conflicts.</p>
<p>The trailing arguments of all the libexplain call are identical to the system call they are describing. This is intended to provide a consistent convention in common with the system calls themselves.</p>
<p><i>3. Read the documentation and you'll get it right.</i></p>
<p>The libexplain library aims to have complete Doxygen documentation for each and every public API call (and internally as well).</p> <h2>MESSAGE CONTENT</h2>
<p>Working on libexplain is a bit like looking at the underside of your car when it is up on the hoist at the mechanic's. There's some ugly stuff under there, plus mud and crud, and users rarely see it. A good error message needs to be informative, even for a user who has been fortunate enough not to have to look at the under‐side very often, and also informative for the mechanic listening to the user's description over the phone. This is no easy task.</p>
<p>Revisiting our first example, the code would like this if it uses libexplain:</p>
 <pre>int fd = explain_open_or_die(&quot;some/thing&quot;, O_RDONLY, 0);</pre> <p>will fail with an error message like this</p>
 <p>open(pathname = &quot;some/file&quot;, flags = O_RDONLY) failed, No such file or directory (2, ENOENT) because there is no &quot;some&quot; directory in the current directory
</p>
<p>This breaks down into three pieces</p>
 <pre><i>system‐call</i> failed, <i>system‐error</i> because
<i>explanation</i></pre>  <h3>Before Because</h3>
<p>It is possible to see the part of the message before “because” as overly technical to non‐technical users, mostly as a result of accurately printing the system call itself at the beginning of the error message. And it looks like <i><a href="/docs/linux/man/1-strace/">strace</a></i>(1) output, for bonus geek points.</p>
 <p>open(pathname = &quot;some/file&quot;, flags = O_RDONLY) failed, No such file or directory (2, ENOENT)
</p>
<p>This part of the error message is essential to the developer when he is writing the code, and equally important to the maintainer who has to read bug reports and fix bugs in the code. It says exactly what failed.</p>
<p>If this text is not presented to the user then the user cannot copy‐and‐paste it into a bug report, and if it isn't in the bug report the maintainer can't know what actually went wrong.</p>
<p>Frequently tech staff will use <i><a href="/docs/linux/man/1-strace/">strace</a></i>(1) or <i>truss</i>(1) to get this exact information, but this avenue is not open when reading bug reports. The bug reporter's system is far far away, and, by now, in a far different state. Thus, this information needs to be in the bug report, which means it must be in the error message.</p>
<p>The system call representation also gives context to the rest of the message. If need arises, the offending system call argument may be referred to by name in the explanation after “because”. In addition, all strings are fully quoted and escaped C strings, so embedded newlines and non‐printing characters will not cause the user's terminal to go haywire.</p>
<p>The <i>system‐error</i> is what comes out of <i>strerror</i>(2), plus the error symbol. Impatient and expert sysadmins could stop reading at this point, but the author's experience to date is that reading further is rewarding. (If it isn't rewarding, it's probably an area of libexplain that can be improved. Code contributions are welcome, of course.)</p> <h3>After Because</h3>
<p>This is the portion of the error message aimed at non‐technical users. It looks beyond the simple system call arguments, and looks for something more specific.</p>
 <p>there is no &quot;some&quot; directory in the current directory
</p>
<p>This portion attempts to explain the proximal cause of the error in plain language, and it is here that internationalization is essential.</p>
<p>In general, the policy is to include as much information as possible, so that the user doesn't need to go looking for it (and doesn't leave it out of the bug report).</p> <h3>Internationalization</h3>
<p>Most of the error messages in the libexplain library have been internationalized. There are no localizations as yet, so if you want the explanations in your native language, please contribute.</p>
<p>The “most of” qualifier, above, relates to the fact that the proof‐of‐concept implementation did not include internationalization support. The code base is being revised progressively, usually as a result of refactoring messages so that each error message string appears in the code exactly once.</p>
<p>Provision has been made for languages that need to assemble the portions of</p>
 <pre><i>system‐call</i> failed, <i>system‐error</i> because <i>explanation</i></pre> <p>in different orders for correct grammar in localized error messages.</p> <h3>Postmortem</h3>
<p>There are times when a program has yet to use libexplain, and you can't use <i><a href="/docs/linux/man/1-strace/">strace</a></i>(1) either. There is an <i>explain</i>(1) command included with libexplain that can be used to decipher error messages, if the state of the underlying system hasn't changed too much.</p>
 <pre>$ <b>explain rename foo /tmp/bar/baz -e ENOENT</b></pre><p>rename(oldpath = &quot;foo&quot;, newpath = &quot;/tmp/bar/baz&quot;) failed, No such file or directory (2, ENOENT) because there is no &quot;bar&quot; directory in the newpath &quot;/tmp&quot; directory</p><pre>$</pre> <p>Note how the path ambiguity is resolved by using the system call argument name. Of course, you have to know the error and the system call for <i>explain</i>(1) to be useful. As an aside, this is one of the ways used by the libexplain automatic test suite to verify that libexplain is working.</p> <h3>Philosophy</h3>
<p>“Tell me everything, including stuff I didn't know to look for.”</p>
<p>The library is implemented in such a way that when statically linked, only the code you actually use will be linked. This is achieved by having one function per source file, whenever feasible.</p>
<p>When it is possible to supply more information, libexplain will do so. The less the user has to track down for themselves, the better. This means that UIDs are accompanied by the user name, GIDs are accompanied by the group name, PIDs are accompanied by the process name, file descriptors and streams are accompanied by the pathname, <i>etc</i>.</p>
<p>When resolving paths, if a path component does not exist, libexplain will look for similar names, in order to suggest alternatives for typographical errors.</p>
<p>The libexplain library tries to use as little heap as possible, and usually none. This is to avoid perturbing the process state, as far as possible, although sometimes it is unavoidable.</p>
<p>The libexplain library attempts to be thread safe, by avoiding global variables, keeping state on the stack as much as possible. There is a single common message buffer, and the functions that use it are documented as not being thread safe.</p>
<p>The libexplain library does not disturb a process's signal handlers. This makes determining whether a pointer would segfault a challenge, but not impossible.</p>
<p>When information is available via a system call as well as available through a /proc entry, the system call is preferred. This is to avoid disturbing the process's state. There are also times when no file descriptors are available.</p>
<p>The libexplain library is compiled with large file support. There is no large/small schizophrenia. Where this affects the argument types in the API, and error will be issued if the necessary large file defines are absent.</p>
<p>FIXME: Work is needed to make sure that file system quotas are handled in the code. This applies to some <i><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></i>(2) boundaries, as well.</p>
<p>There are cases when relatives paths are uninformative. For example: system daemons, servers and background processes. In these cases, absolute paths are used in the error explanations.</p> <h2>PATH RESOLUTION</h2>
<p>Short version: see <i><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></i>(7).</p>
<p>Long version: Most users have never heard of <i><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></i>(7), and many advanced users have never read it. Here is an annotated version:</p> <h3>Step 1: Start of the resolution process</h3>
<p>If the pathname starts with the slash (“/”) character, the starting lookup directory is the root directory of the calling process.</p>
<p>If the pathname does not start with the slash(“/”) character, the starting lookup directory of the resolution process is the current working directory of the process.</p> <h3>Step 2: Walk along the path</h3>
<p>Set the current lookup directory to the starting lookup directory. Now, for each non‐final component of the pathname, where a component is a substring delimited by slash (“/”) characters, this component is looked up in the current lookup directory.</p>
<p>If the process does not have search permission on the current lookup directory, an EACCES error is returned (&quot;Permission denied&quot;).</p>
 <p>open(pathname = &quot;/home/archives/.ssh/private_key&quot;, flags = O_RDONLY) failed, Permission denied (13, EACCES) because the process does not have search permission to the pathname &quot;/home/archives/.ssh&quot; directory, the process effective GID 1000 &quot;pmiller&quot; does not match the directory owner 1001 &quot;archives&quot; so the owner permission mode &quot;rwx&quot; is ignored, the others permission mode is &quot;---&quot;, and the process is not privileged (does not have the DAC_READ_SEARCH capability)
</p>

<p>If the component is not found, an ENOENT error is returned (&quot;No such file or directory&quot;).</p>
 <p>unlink(pathname = &quot;/home/microsoft/rubbish&quot;) failed, No such file or directory (2, ENOENT) because there is no &quot;microsoft&quot; directory in the pathname &quot;/home&quot; directory
</p>

<p>There is also some support for users when they mis‐type pathnames, making suggestions when ENOENT is returned:</p>
 <p>open(pathname = &quot;/user/include/fcntl.h&quot;, flags = O_RDONLY) failed, No such file or directory (2, ENOENT) because there is no &quot;user&quot; directory in the pathname &quot;/&quot; directory, did you mean the &quot;usr&quot; directory instead?
</p>

<p>If the component is found, but is neither a directory nor a symbolic link, an ENOTDIR error is returned (&quot;Not a directory&quot;).</p>
 <p>open(pathname = &quot;/home/pmiller/.netrc/lca&quot;, flags = O_RDONLY) failed, Not a directory (20, ENOTDIR) because the &quot;.netrc&quot; regular file in the pathname &quot;/home/pmiller&quot; directory is being used as a directory when it is not
</p>

<p>If the component is found and is a directory, we set the current lookup directory to that directory, and go to the next component.</p>
<p>If the component is found and is a symbolic link (symlink), we first resolve this symbolic link (with the current lookup directory as starting lookup directory). Upon error, that error is returned. If the result is not a directory, an ENOTDIR error is returned.</p>
 <p>unlink(pathname = &quot;/tmp/dangling/rubbish&quot;) failed, No such file or directory (2, ENOENT) because the &quot;dangling&quot; symbolic link in the pathname &quot;/tmp&quot; directory refers to &quot;nowhere&quot; that does not exist
</p>
<p>If the resolution of the symlink is successful and returns a directory, we set the current lookup directory to that directory, and go to the next component. Note that the resolution process here involves recursion. In order to protect the kernel against stack overflow, and also to protect against denial of service, there are limits on the maximum recursion depth, and on the maximum number of symbolic links followed. An ELOOP error is returned when the maximum is exceeded (&quot;Too many levels of symbolic links&quot;).</p>
 <p>open(pathname = &quot;/tmp/dangling&quot;, flags = O_RDONLY) failed, Too many levels of symbolic links (40, ELOOP) because a symbolic link loop was encountered in pathname, starting at &quot;/tmp/dangling&quot;
</p>
<p>It is also possible to get an ELOOP or EMLINK error if there are too many symlinks, but no loop was detected.</p>
 <p>open(pathname = &quot;/tmp/rabbit‐hole&quot;, flags = O_RDONLY) failed, Too many levels of symbolic links (40, ELOOP) because too many symbolic links were encountered in pathname (8)
</p>
<p>Notice how the actual limit is also printed.</p> <h3>Step 3: Find the final entry</h3>
<p>The lookup of the final component of the pathname goes just like that of all other components, as described in the previous step, with two differences:</p>
<dl> 
<dt>(i)</dt> 
<dd>The final component need not be a directory (at least as far as the path resolution process is concerned. It may have to be a directory, or a non‐directory, because of the requirements of the specific system call).</dd> 
<dt>(ii)</dt> 
<dd>It is not necessarily an error if the final component is not found; maybe we are just creating it. The details on the treatment of the final entry are described in the manual pages of the specific system calls.</dd> 
<dt>(iii)</dt> 
<dd>It is also possible to have a problem with the last component if it is a symbolic link and it should not be followed. For example, using the <i><a href="/docs/linux/man/2-open/">open</a></i>(2) O_NOFOLLOW flag:  </dd>
</dl> <p>open(pathname = &quot;a‐symlink&quot;, flags = O_RDONLY | O_NOFOLLOW) failed, Too many levels of symbolic links (ELOOP) because O_NOFOLLOW was specified but pathname refers to a symbolic link
</p>

<dl> 
<dt>(iv)</dt> 
<dd>It is common for users to make mistakes when typing pathnames. The libexplain library attempts to make suggestions when ENOENT is returned, for example:  </dd>
</dl> <p>open(pathname = &quot;/usr/include/filecontrl.h&quot;, flags = O_RDONLY) failed, No such file or directory (2, ENOENT) because there is no &quot;filecontrl.h&quot; regular file in the pathname &quot;/usr/include&quot; directory, did you mean the &quot;fcntl.h&quot; regular file instead?
</p>

<dl> 
<dt>(v)</dt> 
<dd>It is also possible that the final component is required to be something other than a regular file:  </dd>
</dl> <p>readlink(pathname = &quot;just‐a‐file&quot;, data = 0x7F930A50, data_size = 4097) failed, Invalid argument (22, EINVAL) because pathname is a regular file, not a symbolic link
</p>

<dl> 
<dt>(vi)</dt> 
<dd>FIXME: handling of the &quot;t&quot; bit.</dd>
</dl> <h3>Limits</h3>
<p>There are a number of limits with regards to pathnames and filenames.</p>
<dl> 
<dt>Pathname length limit</dt> 
<dd>There is a maximum length for pathnames. If the pathname (or some intermediate pathname obtained while resolving symbolic links) is too long, an ENAMETOOLONG error is returned (&quot;File name too long&quot;). Notice how the system limit is included in the error message.  </dd>
</dl> <p>open(pathname = &quot;<i>very...long</i>&quot;, flags = O_RDONLY) failed, File name too long (36, ENAMETOOLONG) because pathname exceeds the system maximum path length (4096)
</p>

<dl> 
<dt>Filename length limit</dt> 
<dd>Some Unix variants have a limit on the number of bytes in each path component. Some of them deal with this silently, and some give ENAMETOOLONG; the libexplain library uses <i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3) _PC_NO_TRUNC to tell which. If this error happens, the libexplain library will state the limit in the error message, the limit is obtained from <i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3) _PC_NAME_MAX. Notice how the system limit is included in the error message.  </dd>
</dl> <p>open(pathname = &quot;<i>system7/only-had-14-characters</i>&quot;, flags = O_RDONLY) failed, File name too long (36, ENAMETOOLONG) because &quot;only-had-14-characters&quot; component is longer than the system limit (14)
</p>

<dl> 
<dt>Empty pathname</dt> 
<dd>In the original Unix, the empty pathname referred to the current directory. Nowadays POSIX decrees that an empty pathname must not be resolved successfully.  </dd>
</dl> <p>open(pathname = &quot;&quot;, flags = O_RDONLY) failed, No such file or directory (2, ENOENT) because POSIX decrees that an empty pathname must not be resolved successfully
</p>
 <h3>Permissions</h3>
<p>The permission bits of a file consist of three groups of three bits. The first group of three is used when the effective user ID of the calling process equals the owner ID of the file. The second group of three is used when the group ID of the file either equals the effective group ID of the calling process, or is one of the supplementary group IDs of the calling process. When neither holds, the third group is used.</p>
 <p>open(pathname = &quot;/etc/passwd&quot;, flags = O_WRONLY) failed, Permission denied (13, EACCES) because the process does not have write permission to the &quot;passwd&quot; regular file in the pathname &quot;/etc&quot; directory, the process effective UID 1000 &quot;pmiller&quot; does not match the regular file owner 0 &quot;root&quot; so the owner permission mode &quot;rw-&quot; is ignored, the others permission mode is &quot;r--&quot;, and the process is not privileged (does not have the DAC_OVERRIDE capability)
</p>
<p>Some considerable space is given to this explanation, as most users do not know that this is how the permissions system works. In particular: the owner, group and other permissions are exclusive, they are not “OR”ed together.</p> <h2>STRANGE AND INTERESTING SYSTEM CALLS</h2>
<p>The process of writing a specific error handler for each system call often reveals interesting quirks and boundary conditions, or obscure <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) values.</p> <h3>ENOMEDIUM, No medium found</h3>
<p>The act of copying a CD was the source of the title for this paper.</p>
 <pre>$ <b>dd if=/dev/cdrom of=fubar.iso</b>
dd: opening “/dev/cdrom”: No medium found
$</pre> <p>The author wondered why his computer was telling him there is no such thing as a psychic medium. Quite apart from the fact that huge numbers of native English speakers are not even aware that “media” is a plural, let alone that “medium” is its singular, the string returned by <i><a href="/docs/linux/man/3-strerror/">strerror</a></i>(3) for ENOMEDIUM is so terse as to be almost completely free of content.</p>
<p>When <i><a href="/docs/linux/man/2-open/">open</a></i>(2) returns ENOMEDIUM it would be nice if the libexplain library could expand a little on this, based on the type of drive it is. For example: <br/> ... because there is no disk in the floppy drive <br/> ... because there is no disc in the CD‐ROM drive <br/> ... because there is no tape in the tape drive <br/> ... because there is no memory stick in the card reader</p>
<p>And so it came to pass...</p>
 <p>open(pathname = &quot;/dev/cdrom&quot;, flags = O_RDONLY) failed, No medium found (123, ENOMEDIUM) because there does not appear to be a disc in the CD‐ROM drive
</p>
<p>The trick, that the author was previously unaware of, was to open the device using the O_NONBLOCK flag, which will allow you to open a drive with no medium in it. You then issue device specific <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) requests until you figure out what the heck it is. (Not sure if this is POSIX, but it also seems to work that way in BSD and Solaris, according to the <i><a href="/docs/linux/man/1-wodim/">wodim</a></i>(1) sources.)</p>
<p>Note also the differing uses of “disk” and “disc” in context. The CD standard originated in France, but everything else has a “k”.</p> <h3>EFAULT, Bad address</h3>
<p>Any system call that takes a pointer argument can return EFAULT. The libexplain library can figure out which argument is at fault, and it does it without disturbing the process (or thread) signal handling.</p>
<p>When available, the <i><a href="/docs/linux/man/2-mincore/">mincore</a></i>(2) system call is used, to ask if the memory region is valid. It can return three results: mapped but not in physical memory, mapped and in physical memory, and not mapped. When testing the validity of a pointer, the first two are “yes” and the last one is “no”.</p>
<p>Checking C strings are more difficult, because instead of a pointer and a size, we only have a pointer. To determine the size we would have to find the NUL, and that could segfault, catch‐22.</p>
<p>To work around this, the libexplain library uses the <i><a href="/docs/linux/man/2-lstat/">lstat</a></i>(2) sysem call (with a known good second argument) to test C strings for validity. A failure return &amp;&amp; errno == EFAULT is a “no”, and anythng else is a “yes”. This, of course limits strings to PATH_MAX characters, but that usually isn't a problem for the libexplain library, because that is almost always the longest strings it cares about.</p> <h3>EMFILE, Too many open files</h3>
<p>This error occurs when a process already has the maximum number of file descriptors open. If the actual limit is to be printed, and the libexplain library tries to, you can't open a file in /proc to read what it is.</p>
 <pre>open_max = sysconf(_SC_OPEN_MAX);</pre> <p>This one wasn't so difficult, there is a <i><a href="/docs/linux/man/3-sysconf/">sysconf</a></i>(3) way of obtaining the limit.</p> <h3>ENFILE, Too many open files in system</h3>
<p>This error occurs when the system limit on the total number of open files has been reached. In this case there is no handy <i><a href="/docs/linux/man/3-sysconf/">sysconf</a></i>(3) way of obtain the limit.</p>
<p>Digging deeper, one may discover that on Linux there is a /proc entry we could read to obtain this value. Catch‐22: we are out of file descriptors, so we can't open a file to read the limit.</p>
<p>On Linux there is a system call to obtain it, but it has no [e]glibc wrapper function, so you have to all it very carefully:</p>
 <pre>long
explain_maxfile(void)
{
#ifdef __linux__
    struct __sysctl_args args;
    int32_t maxfile;
    size_t maxfile_size = sizeof(maxfile);
    int name[] = { CTL_FS, FS_MAXFILE };
    memset(&amp;args, 0, sizeof(struct __sysctl_args));
    args.name = name;
    args.nlen = 2;
    args.oldval = &amp;maxfile;
    args.oldlenp = &amp;maxfile_size;
    if (syscall(SYS__sysctl, &amp;args) &gt;= 0)
        return maxfile;
#endif
    return -1;
}</pre> <p>This permits the limit to be included in the error message, when available.</p> <h3>EINVAL “Invalid argument” <i>vs</i> ENOSYS “Function not implemented”</h3>
<p>Unsupported actions (such as <i><a href="/docs/linux/man/2-symlink/">symlink</a></i>(2) on a FAT file system) are not reported consistently from one system call to the next. It is possible to have either EINVAL or ENOSYS returned.</p>
<p>As a result, attention must be paid to these error cases to get them right, particularly as the EINVAL could also be referring to problems with one or more system call arguments.</p> <h3>Note that <b><i>errno</i></b>(3) is not always set</h3>
<p>There are times when it is necessary to read the [e]glibc sources to determine how and when errors are returned for some system calls.</p>
<dl> 
<dt><i><a href="/docs/linux/man/3-feof/">feof</a></i>(3), <i><a href="/docs/linux/man/3-fileno/">fileno</a></i>(3)</dt> 
<dd>It is often assumed that these functions cannot return an error. This is only true if the <i>stream</i> argument is valid, however they are capable of detecting an invalid pointer.</dd> 
<dt><i><a href="/docs/linux/man/3-fpathconf/">fpathconf</a></i>(3), <i><a href="/docs/linux/man/3-pathconf/">pathconf</a></i>(3)</dt> 
<dd>The return value of <i><a href="/docs/linux/man/2-fpathconf/">fpathconf</a></i>(2) and <i><a href="/docs/linux/man/2-pathconf/">pathconf</a></i>(2) could legitimately be -1, so it is necessary to see if <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) has been explicitly set.</dd> 
<dt><i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2)</dt> 
<dd>The return value of <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) could legitimately be -1, so it is necessary to see if <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) has been explicitly set.</dd> 
<dt><i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3)</dt> 
<dd>The return value of <i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3) is NULL for both errors and end‐of‐file. It is necessary to see if <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) has been explicitly set.</dd> 
<dt><i><a href="/docs/linux/man/3-setbuf/">setbuf</a></i>(3), <i><a href="/docs/linux/man/3-setbuffer/">setbuffer</a></i>(3), <i><a href="/docs/linux/man/3-setlinebuf/">setlinebuf</a></i>(3), <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3)</dt> 
<dd>All but the last of these functions return void. And <i><a href="/docs/linux/man/3-setvbuf/">setvbuf</a></i>(3) is only documented as returning “non‐zero” on error. It is necessary to see if <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) has been explicitly set.</dd> 
<dt><i><a href="/docs/linux/man/3-strtod/">strtod</a></i>(3), <i><a href="/docs/linux/man/3-strtol/">strtol</a></i>(3), <i><a href="/docs/linux/man/3-strtold/">strtold</a></i>(3), <i><a href="/docs/linux/man/3-strtoll/">strtoll</a></i>(3), <i><a href="/docs/linux/man/3-strtoul/">strtoul</a></i>(3), <i><a href="/docs/linux/man/3-strtoull/">strtoull</a></i>(3)</dt> 
<dd>These functions return 0 on error, but that is also a legitimate return value. It is necessary to see if <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) has been explicitly set.</dd> 
<dt><i><a href="/docs/linux/man/3-ungetc/">ungetc</a></i>(3)</dt> 
<dd>While only a single character of backup is mandated by the ANSI C standard, it turns out that [e]glibc permits more... but that means it can fail with ENOMEM. It can also fail with EBADF if <i>fp</i> is bogus. Most difficult of all, if you pass EOF an error return occurs, but errno is not set.</dd>
</dl>
<p>The libexplain library detects all of these errors correctly, even in cases where the error values are poorly documented, if at all.</p> <h3>ENOSPC, No space left on device</h3>
<p>When this error refers to a file on a file system, the libexplain library prints the mount point of the file system with the problem. This can make the source of the error much clearer.</p>
 <p>write(fildes = 1 &quot;example&quot;, data = 0xbfff2340, data_size = 5) failed, No space left on device (28, ENOSPC) because the file system containing fildes (&quot;/home&quot;) has no more space for data
</p>
<p>As more special device support is added, error messages are expected to include the device name and actual size of the device.</p> <h3>EROFS, Read‐only file system</h3>
<p>When this error refers to a file on a file system, the libexplain library prints the mount point of the file system with the problem. This can make the source of the error much clearer.</p>
<p>As more special device support is added, error messages are expected to include the device name and type.</p>
 <p>open(pathname = &quot;/dev/fd0&quot;, O_RDWR, 0666) failed, Read‐only file system (30, EROFS) because the floppy disk has the write protect tab set
</p>

<p>...because a CD‐ROM is not writable <br/> ...because the memory card has the write protect tab set <br/> ...because the ½ inch magnetic tape does not have a write ring</p> <h3>rename</h3>
<p>The <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) system call is used to change the location or name of a file, moving it between directories if required. If the destination pathname already exists it will be atomically replaced, so that there is no point at which another process attempting to access it will find it missing.</p>
<p>There are limitations, however: you can only rename a directory on top of another directory if the destination directory is not empty.</p>
 <p>rename(oldpath = &quot;foo&quot;, newpath = &quot;bar&quot;) failed, Directory not empty (39, ENOTEMPTY) because newpath is not an empty directory; that is, it contains entries other than &quot;.&quot; and &quot;..&quot;
</p>
<p>You can't rename a directory on top of a non‐directory, either.</p>
 <p>rename(oldpath = &quot;foo&quot;, newpath = &quot;bar&quot;) failed, Not a directory (20, ENOTDIR) because oldpath is a directory, but newpath is a regular file, not a directory
</p>
<p>Nor is the reverse allowed</p>
 <p>rename(oldpath = &quot;foo&quot;, newpath = &quot;bar&quot;) failed, Is a directory (21, EISDIR) because newpath is a directory, but oldpath is a regular file, not a directory
</p>

<p>This, of course, makes the libexplain library's job more complicated, because the <i><a href="/docs/linux/man/2-unlink/">unlink</a></i>(2) or <i><a href="/docs/linux/man/2-rmdir/">rmdir</a></i>(2) system call is called implicitly by <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2), and so all of the <i><a href="/docs/linux/man/2-unlink/">unlink</a></i>(2) or <i><a href="/docs/linux/man/2-rmdir/">rmdir</a></i>(2) errors must be detected and handled, as well.</p> <h3>dup2</h3>
<p>The <i><a href="/docs/linux/man/2-dup2/">dup2</a></i>(2) system call is used to create a second file descriptor that references the same object as the first file descriptor. Typically this is used to implement shell input and output redirection.</p>
<p>The fun thing is that, just as <i><a href="/docs/linux/man/2-rename/">rename</a></i>(2) can atomically rename a file on top of an existing file and remove the old file, <i><a href="/docs/linux/man/2-dup2/">dup2</a></i>(2) can do this onto an already‐open file descriptor.</p>
<p>Once again, this makes the libexplain library's job more complicated, because the <i><a href="/docs/linux/man/2-close/">close</a></i>(2) system call is called implicitly by <i><a href="/docs/linux/man/2-dup2/">dup2</a></i>(2), and so all of <i><a href="/docs/linux/man/2-close/">close</a></i>(2)'s errors must be detected and handled, as well.</p> <h2>ADVENTURES IN IOCTL SUPPORT</h2>
<p>The <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) system call provides device driver authors with a way to communicate with user‐space that doesn't fit within the existing kernel API. See <i><a href="/docs/linux/man/2-ioctl_list/">ioctl_list</a></i>(2).</p> <h3>Decoding Request Numbers</h3>
<p>From a cursory look at the <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) interface, there would appear to be a large but finite number of possible <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) requests. Each different <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) request is effectively another system call, but without any type‐safety at all - the compiler can't help a programmer get these right. This was probably the motivation behind <i><a href="/docs/linux/man/3-tcflush/">tcflush</a></i>(3) and friends.</p>
<p>The initial impression is that you could decode <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) requests using a huge switch statement. This turns out to be infeasible because one very rapidly discovers that it is impossible to include all of the necessary system headers defining the various <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) requests, because they have a hard time playing nicely with each other.</p>
<p>A deeper look reveals that there is a range of “private” request numbers, and device driver authors are encouraged to use them. This means that there is a far larger possible set of requests, with ambiguous request numbers, than are immediately apparent. Also, there are some historical ambiguities as well.</p>
<p>We already knew that the switch was impractical, but now we know that to select the appropriate request name and explanation we must consider not only the request number but also the file descriptor.</p>
<p>The implementation of <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) support within the libexplain library is to have a table of pointers to <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) request descriptors. Each of these descriptors includes an optional pointer to a disambiguation function.</p>
<p>Each request is actually implemented in a separate source file, so that the necessary include files are relieved of the obligation to play nicely with others.</p> <h3>Representation</h3>
<p>The philosophy behind the libexplain library is to provide as much information as possible, including an accurate representation of the system call. In the case of <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) this means printing the correct request number (by name) and also a correct (or at least useful) representation of the third argument.</p>
<p>The <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) prototype looks like this:</p>
 <pre>int ioctl(int fildes, int request, ...);</pre> <p>which should have your type‐safety alarms going off. Internal to [e]glibc, this is turned into a variety of forms:</p>
 <pre>int __ioctl(int fildes, int request, long arg);
int __ioctl(int fildes, int request, void *arg);</pre> <p>and the Linux kernel syscall interface expects</p>
 <p>asmlinkage long sys_ioctl(unsigned int fildes, unsigned int request, unsigned long arg);
</p>
<p>The extreme variability of the third argument is a challenge, when the libexplain library tries to print a representation of that third argument. However, once the request number has been disambiguated, each entry in the the libexplain library's ioctl table has a custom print_data function (OO done manually).</p> <h3>Explanations</h3>
<p>There are fewer problems determining the explanation to be used. Once the request number has been disambiguated, each entry in the libexplain library's ioctl table has a custom print_explanation function (again, OO done manually).</p>
<p>Unlike section 2 and section 3 system calls, most <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) requests have no errors documented. This means, to give good error descriptions, it is necessary to read kernel sources to discover</p>
<dl> 
<dt>•</dt> 
<dd>what <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) values may be returned, and</dd> 
<dt>•</dt> 
<dd>the cause of each error.</dd>
</dl>
<p>Because of the OO nature of function call dispatching within the kernel, you need to read <i>all</i> sources implementing that <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) request, not just the generic implementation. It is to be expected that different kernels will have different error numbers and subtly different error causes.</p> <h3>EINVAL <i>vs</i> ENOTTY</h3>
<p>The situation is even worse for <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) requests than for system calls, with EINVAL and ENOTTY both being used to indicate that an <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) request is inappropriate in that context, and occasionally ENOSYS, ENOTSUP and EOPNOTSUPP (meant to be used for sockets) as well. There are comments in the Linux kernel sources that seem to indicate a progressive cleanup is in progress. For extra chaos, BSD adds ENOIOCTL to the confusion.</p>
<p>As a result, attention must be paid to these error cases to get them right, particularly as the EINVAL could also be referring to problems with one or more system call arguments.</p> <h3>intptr_t</h3>
<p>The C99 standard defines an integer type that is guaranteed to be able to hold any pointer without representation loss.</p>
<p>The above function syscall prototype would be better written</p>
 <p>long sys_ioctl(unsigned int fildes, unsigned int request, intptr_t arg);
</p>
<p>The problem is the cognitive dissonance induced by device‐specific or file‐system‐specific <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) implementations, such as:</p>
 <p>long vfs_ioctl(struct file *filp, unsigned int cmd, unsigned long arg);
</p>
<p>The majority of <i><a href="/docs/linux/man/2-ioctl/">ioctl</a></i>(2) requests actually have an int *arg third argument. But having it declared long leads to code treating this as long *arg. This is harmless on 32‐bits (sizeof(long) == sizeof(int)) but nasty on 64‐bits (sizeof(long) != sizeof(int)). Depending on the endian‐ness, you do or don't get the value you expect, but you <i>always</i> get a memory scribble or stack scribble as well.</p>
<p>Writing all of these as</p>
 <pre>int ioctl(int fildes, int request, ...);
int __ioctl(int fildes, int request, intptr_t arg);</pre><p>long sys_ioctl(unsigned int fildes, unsigned int request, intptr_t arg);
<br/>
long vfs_ioctl(struct file *filp, unsigned int cmd, intptr_t arg);
</p>
<p>emphasizes that the integer is only an integer to represent a quantity that is almost always an unrelated pointer type.</p> <h2>CONCLUSION</h2>
<p>Use libexplain, your users will like it.</p> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>

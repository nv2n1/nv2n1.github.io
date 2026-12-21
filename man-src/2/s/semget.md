---

title: "semget(2)"
name: "semget"
section: "2"
letter: "s"
url: "/docs/linux/man/2-semget/"
description: "semget – get a System V semaphore set identifier"
---

<p>semget – get a System V semaphore set identifier</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sem.h&gt;
int semget(key_t key, int
    nsems, int semflg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>semget</b>() system call returns the System V semaphore set identifier associated with the argument <i>key</i>. It may be used either to obtain the identifier of a previously created semaphore set (when <i>semflg</i> is zero and <i>key</i> does not have the value <b>IPC_PRIVATE</b>), or to create a new set.</p>
<p>A new set of <i>nsems</i> semaphores is created if <i>key</i> has the value <b>IPC_PRIVATE</b> or if no existing semaphore set is associated with <i>key</i> and <b>IPC_CREAT</b> is specified in <i>semflg</i>.</p>
<p>If <i>semflg</i> specifies both <b>IPC_CREAT</b> and <b>IPC_EXCL</b> and a semaphore set already exists for <i>key</i>, then <b>semget</b>() fails with <i>errno</i> set to <b>EEXIST</b>. (This is analogous to the effect of the combination <b>O_CREAT | O_EXCL</b> for <b><a href="/docs/linux/man/2-open/">open</a></b>(2).)</p>
<p>Upon creation, the least significant 9 bits of the argument <i>semflg</i> define the permissions (for owner, group, and others) for the semaphore set. These bits have the same format, and the same meaning, as the <i>mode</i> argument of <b><a href="/docs/linux/man/2-open/">open</a></b>(2) (though the execute permissions are not meaningful for semaphores, and write permissions mean permission to alter semaphore values).</p>
<p>When creating a new semaphore set, <b>semget</b>() initializes the set's associated data structure, <i>semid_ds</i> (see <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2)), as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>sem_perm.cuid</i> and <i>sem_perm.uid</i> are set to the effective user ID of the calling process.</dd> 
<dt>•</dt> 
<dd><i>sem_perm.cgid</i> and <i>sem_perm.gid</i> are set to the effective group ID of the calling process.</dd> 
<dt>•</dt> 
<dd>The least significant 9 bits of <i>sem_perm.mode</i> are set to the least significant 9 bits of <i>semflg</i>.</dd> 
<dt>•</dt> 
<dd><i>sem_nsems</i> is set to the value of <i>nsems</i>.</dd> 
<dt>•</dt> 
<dd><i>sem_otime</i> is set to 0.</dd> 
<dt>•</dt> 
<dd><i>sem_ctime</i> is set to the current time.</dd>
</dl>
<p>The argument <i>nsems</i> can be 0 (a don't care) when a semaphore set is not being created. Otherwise, <i>nsems</i> must be greater than 0 and less than or equal to the maximum number of semaphores per semaphore set (<b>SEMMSL</b>).</p>
<p>If the semaphore set already exists, the permissions are verified.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>semget</b>() returns the semaphore set identifier (a nonnegative integer). On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A semaphore set exists for <i>key</i>, but the calling process does not have permission to access the set, and does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><b>IPC_CREAT</b> and <b>IPC_EXCL</b> were specified in <i>semflg</i>, but a semaphore set already exists for <i>key</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>nsems</i> is less than 0 or greater than the limit on the number of semaphores per semaphore set (<b>SEMMSL</b>).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A semaphore set corresponding to <i>key</i> already exists, but <i>nsems</i> is larger than the number of semaphores in that set.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No semaphore set exists for <i>key</i> and <i>semflg</i> did not specify <b>IPC_CREAT</b>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>A semaphore set has to be created but the system does not have enough memory for the new data structure.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>A semaphore set has to be created but the system limit for the maximum number of semaphore sets (<b>SEMMNI</b>), or the system wide maximum number of semaphores (<b>SEMMNS</b>), would be exceeded.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SVr4, POSIX.1-2001.</p> <h2>NOTES</h2>
<p><b>IPC_PRIVATE</b> isn't a flag field but a <i>key_t</i> type. If this special value is used for <i>key</i>, the system call ignores all but the least significant 9 bits of <i>semflg</i> and creates a new semaphore set (on success).</p> <h3>Semaphore initialization</h3>
<p>The values of the semaphores in a newly created set are indeterminate. (POSIX.1-2001 and POSIX.1-2008 are explicit on this point, although POSIX.1-2008 notes that a future version of the standard may require an implementation to initialize the semaphores to 0.) Although Linux, like many other implementations, initializes the semaphore values to 0, a portable application cannot rely on this: it should explicitly initialize the semaphores to the desired values.</p>
<p>Initialization can be done using <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2) <b>SETVAL</b> or <b>SETALL</b> operation. Where multiple peers do not know who will be the first to initialize the set, checking for a nonzero <i>sem_otime</i> in the associated data structure retrieved by a <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2) <b>IPC_STAT</b> operation can be used to avoid races.</p> <h3>Semaphore limits</h3>
<p>The following limits on semaphore set resources affect the <b>semget</b>() call:</p>
<dl> 
<dt><b>SEMMNI</b></dt> 
<dd>System-wide limit on the number of semaphore sets. Before Linux 3.19, the default value for this limit was 128. Since Linux 3.19, the default value is 32,000. On Linux, this limit can be read and modified via the fourth field of <i>/proc/sys/kernel/sem</i>.</dd> 
<dt><b>SEMMSL</b></dt> 
<dd>Maximum number of semaphores per semaphore ID. Before Linux 3.19, the default value for this limit was 250. Since Linux 3.19, the default value is 32,000. On Linux, this limit can be read and modified via the first field of <i>/proc/sys/kernel/sem</i>.</dd> 
<dt><b>SEMMNS</b></dt> 
<dd>System-wide limit on the number of semaphores: policy dependent (on Linux, this limit can be read and modified via the second field of <i>/proc/sys/kernel/sem</i>). Note that the number of semaphores system-wide is also limited by the product of <b>SEMMSL</b> and <b>SEMMNI</b>.</dd>
</dl> <h2>BUGS</h2>
<p>The name choice <b>IPC_PRIVATE</b> was perhaps unfortunate, <b>IPC_NEW</b> would more clearly show its function.</p> <h2>EXAMPLES</h2>
<p>The program shown below uses <b>semget</b>() to create a new semaphore set or retrieve the ID of an existing set. It generates the <i>key</i> for <b>semget</b>() using <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3). The first two command-line arguments are used as the <i>pathname</i> and <i>proj_id</i> arguments for <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3). The third command-line argument is an integer that specifies the <i>nsems</i> argument for <b>semget</b>(). Command-line options can be used to specify the <b>IPC_CREAT</b> (<i>-c</i>) and <b>IPC_EXCL</b> (<i>-x</i>) flags for the call to <b>semget</b>(). The usage of this program is demonstrated below.</p>
<p>We first create two files that will be used to generate keys using <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3), create two semaphore sets using those files, and then list the sets using <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1):</p>

<pre>$<b> touch mykey mykey2</b>;
$<b> ./t_semget -c mykey p 1</b>;
ID = 9
$<b> ./t_semget -c mykey2 p 2</b>;
ID = 10
$<b> ipcs -s</b>;
------ Semaphore Arrays --------
key        semid      owner      perms      nsems
0x7004136d 9          mtk        600        1
0x70041368 10         mtk        600        2
</pre><p>Next, we demonstrate that when <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2) is given the same <i>key</i> (as generated by the same arguments to <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3)), it returns the ID of the already existing semaphore set:</p>

<pre>$<b> ./t_semget -c mykey p 1</b>;
ID = 9
</pre><p>Finally, we demonstrate the kind of collision that can occur when <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3) is given different <i>pathname</i> arguments that have the same inode number:</p>

<pre>$<b> ln mykey link</b>;
$<b> ls -i1 link mykey</b>;
2233197 link
2233197 mykey
$<b> ./t_semget link p 1</b>;       # Generates same key as 'mykey'
ID = 9
</pre><h3>Program source</h3>

<pre>/* t_semget.c
   Licensed under GNU General Public License v2 or later.
*/
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/ipc.h&gt;
#include &lt;sys/sem.h&gt;
#include &lt;unistd.h&gt;
static void
usage(const char *pname)
{
    fprintf(stderr, &quot;Usage: %s [-cx] pathname proj-id num-sems\n&quot;,
            pname);
    fprintf(stderr, &quot;    -c           Use IPC_CREAT flag\n&quot;);
    fprintf(stderr, &quot;    -x           Use IPC_EXCL flag\n&quot;);
    exit(EXIT_FAILURE);
}
int
main(int argc, char *argv[])
{
    int    semid, nsems, flags, opt;
    key_t  key;
    flags = 0;
    while ((opt = getopt(argc, argv, &quot;cx&quot;)) != -1) {
        switch (opt) {
        case 'c': flags |= IPC_CREAT;   break;
        case 'x': flags |= IPC_EXCL;    break;
        default:  usage(argv[0]);
        }
    }
    if (argc != optind + 3)
        usage(argv[0]);
    key = ftok(argv[optind], argv[optind + 1][0]);
    if (key == -1) {
        perror(&quot;ftok&quot;);
        exit(EXIT_FAILURE);
    }
    nsems = atoi(argv[optind + 2]);
    semid = semget(key, nsems, flags | 0600);
    if (semid == -1) {
        perror(&quot;semget&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;ID = %d\n&quot;, semid);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2), <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>

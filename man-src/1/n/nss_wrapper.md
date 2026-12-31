---

title: "nss_wrapper(1)"
name: "nss_wrapper"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nss_wrapper/"
description: "nss_wrapper – A wrapper for the user, group and hosts NSS API"
---

<p>nss_wrapper – A wrapper for the user, group and hosts NSS API</p> <h2>SYNOPSIS</h2>
<pre><code>LD_PRELOAD=libnss_wrapper.so NSS_WRAPPER_PASSWD=/path/to/passwd NSS_WRAPPER_GROUP=/path/to/group NSS_WRAPPER_HOSTS=/path/to/host ./myapplication</code></pre><h2>DESCRIPTION</h2>
<p>There are projects which provide daemons needing to be able to create, modify and delete Unix users. Or just switch user ids to interact with the system e.g. a user space file server. To be able to test that you need the privilege to modify the passwd and groups file. With nss_wrapper it is possible to define your own passwd and groups file which will be used by software to act correctly while under test.</p>
<p>If you have a client and server under test they normally use functions to resolve network names to addresses (dns) or vice versa. The nss_wrappers allow you to create a hosts file to setup name resolution for the addresses you use with socket_wrapper.</p>

<p>•Provides information for user and group accounts.</p>

<p>•Network name resolution using a hosts file.</p>

<p>•Loading and testing of NSS modules.</p> <h2>LIMITATIONS</h2>
<p>Some calls in nss_wrapper will only work if uid_wrapper is loaded and active. One of this functions is initgroups() which needs to run setgroups() to set the groups for the user. setgroups() is wrapped by uid_wrapper.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>NSS_WRAPPER_PASSWD</b>, <b>NSS_WRAPPER_GROUP</b></p>
<p>For user and group accounts you need to create two files: <i>passwd</i> and <i>group</i>. The format of the passwd file we support is:</p>
<p>name:password:UID:GID:GECOS:directory:shell</p>
<p>The format of the group file we support is:</p>
<p>group_name:password:GID:user_list</p>
<p>They are also described in <i>man passwd.5</i> and <i>man group.5</i> on Linux. You can fill these files with made up accounts. You point nss_wrapper to them using the two variables NSS_WRAPPER_PASSWD=/path/to/your/passwd and NSS_WRAPPER_GROUP=/path/to/your/group.</p>
<p><b>NSS_WRAPPER_HOSTS</b></p>
<p>If you also need to emulate network name resolution in your environment, especially with socket_wrapper, you can write a hosts file. The format is described in <i>man 5 hosts</i>. Then you can point nss_wrapper to your hosts file using: NSS_WRAPPER_HOSTS=/path/to/your/hosts</p>
<p><b>NSS_WRAPPER_HOSTNAME</b></p>
<p>If you need to return a hostname which is different from the one of your machine is using you can use: NSS_WRAPPER_HOSTNAME=test.example.org</p>
<p><b>NSS_WRAPPER_MODULE_SO_PATH</b>, <b>NSS_WRAPPER_MODULE_FN_PREFIX</b></p>
<p>If you have a project which also provides user and group information out of a database, you normally write your own nss modules. nss_wrapper is able to load nss modules and ask them first before looking into the faked passwd and group file. To point nss_wrapper to the module you can do that using NSS_WRAPPER_MODULE_SO_PATH=/path/to/libnss_yourmodule.so. As each nss module has a special prefix like _nss_winbind_getpwnam() you need to set the prefix too so nss_wrapper can load the functions with NSS_WRAPPER_MODULE_FN_PREFIX=&lt;prefix&gt;.</p>
<p>For _nss_winbind_getpwnam() this would be:</p>
 <pre>NSS_WRAPPER_MODULE_FN_PREFIX=winbind</pre> <p><b>NSS_WRAPPER_DEBUGLEVEL</b></p>
<p>If you need to see what is going on in nss_wrapper itself or try to find a bug, you can enable logging support in nss_wrapper if you built it with debug symbols.</p>
<p>•0 = ERROR</p>

<p>•1 = WARNING</p>

<p>•2 = DEBUG</p>

<p>•3 = TRACE</p> <p><b>NSS_WRAPPER_DISABLE_DEEPBIND</b></p>
<p>This allows you to disable deep binding in nss_wrapper. This is useful for running valgrind tools or sanitizers like (address, undefined, thread).</p> <h2>EXAMPLE</h2> <pre>$ echo &quot;bob:x:1000:1000:bob gecos:/home/test/bob:/bin/false&quot; &gt; passwd
$ echo &quot;root:x:65534:65532:root gecos:/home/test/root:/bin/false&quot; &gt;&gt; passwd
$ echo &quot;users:x:1000:&quot; &gt; group
$ echo &quot;root:x:65532:&quot; &gt;&gt; group
$ LD_PRELOAD=libnss_wrapper.so NSS_WRAPPER_PASSWD=passwd \
  NSS_WRAPPER_GROUP=group getent passwd bob
bob:x:1000:1000:bob gecos:/home/test/bob:/bin/false
$ LD_PRELOAD=libnss_wrapper.so NSS_WRAPPER_HOSTNAME=test.example.org hostname
test.example.org</pre> <h2>AUTHOR</h2>
<p>Samba Team</p>

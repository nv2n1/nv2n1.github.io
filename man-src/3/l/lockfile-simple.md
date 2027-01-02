---
title: "LockFile::Simple(3)"
name: "lockfile-simple"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lockfile-simple/"
description: "LockFile::Simple – simple file locking scheme"
---

<p>LockFile::Simple – simple file locking scheme</p> <h2>SYNOPSIS</h2>
<pre><code> use LockFile::Simple qw(lock trylock unlock);
 # Simple locking using default settings
 lock("/some/file") || die "can't lock /some/file\n";
 warn "already locked\n" unless trylock("/some/file");
 unlock("/some/file");
 # Build customized locking manager object
 $lockmgr = LockFile::Simple-&gt;make(-format =&gt; '%f.lck',
        -max =&gt; 20, -delay =&gt; 1, -nfs =&gt; 1);
 $lockmgr-&gt;lock("/some/file") || die "can't lock /some/file\n";
 $lockmgr-&gt;trylock("/some/file");
 $lockmgr-&gt;unlock("/some/file");
 $lockmgr-&gt;configure(-nfs =&gt; 0);
 # Using lock handles
 my $lock = $lockmgr-&gt;lock("/some/file");
 $lock-&gt;release;</code></pre><h2>DESCRIPTION</h2>
<p>This simple locking scheme is not based on any file locking system calls such as flock() or lockf() but rather relies on basic file system primitives and properties, such as the atomicity of the write() system call. It is not meant to be exempt from all race conditions, especially over NFS. The algorithm used is described below in the <b>ALGORITHM</b> section.</p>
<p>It is possible to customize the locking operations to attempt locking once every 5 seconds for 30 times, or delete stale locks (files that are deemed too ancient) before attempting the locking.</p> <h2>ALGORITHM</h2>
<p>The locking alogrithm attempts to create a <i>lockfile</i> using a temporarily redefined <i>umask</i> (leaving only read rights to prevent further create operations). It then writes the process ID (PID) of the process and closes the file. That file is then re-opened and read. If we are able to read the same PID we wrote, and only that, we assume the locking is successful.</p>
<p>When locking over NFS, i.e. when the one of the potentially locking processes could access the <i>lockfile</i> via NFS, then writing the PID is not enough. We also write the hostname where locking is attempted to ensure the data are unique.</p> <h2>CUSTOMIZING</h2>
<p>Customization is only possible by using the object-oriented interface, since the configuration parameters are stored within the object. The object creation routine &quot;make&quot; can be given configuration parmeters in the form a &quot;hash table list&quot;, i.e. a list of key/value pairs. Those parameters can later be changed via &quot;configure&quot; by specifying a similar list of key/value pairs.</p>
<p>To benefit from the bareword quoting Perl offers, all the parameters must be prefixed with the &quot;-&quot; (minus) sign, as in &quot;-format&quot; for the <i>format</i> parameter.. However, when querying the object, the minus must be omitted, as in &quot;$obj-&gt;format&quot;.</p>
<p>Here are the available configuration parmeters along with their meaning, listed in alphabetical order:</p>
<dl> 
<dt><i>autoclean</i></dt> 
<dd>When true, all locks are remembered and pending ones are automatically released when the process exits normally (i.e. whenever Perl calls the END routines).</dd> 
<dt><i>delay</i></dt> 
<dd>The amount of seconds to wait between locking attempts when the file appears to be already locked. Default is 2 seconds.</dd> 
<dt><i>efunc</i></dt> 
<dd>A function pointer to dereference when an error is to be reported. By default, it redirects to the <b>logerr()</b> routine if you have Log::Agent installed, to Perl's <b>warn()</b> function otherwise. <p>You may set it explicitly to &quot;\&amp;LockFile::Simple::core_warn&quot; to force the use of Perl's <b>warn()</b> function, or to &quot;undef&quot; to suppress logging.</p> </dd> 
<dt><i>ext</i></dt> 
<dd>The locking extension that must be added to the file path to be locked to compute the <i>lockfile</i> path. Default is &quot;.lock&quot; (note that &quot;.&quot; is part of the extension and can therefore be changed). Ignored when <i>format</i> is also used.</dd> 
<dt><i>format</i></dt> 
<dd>Using this parmeter supersedes the <i>ext</i> parmeter. The formatting string specified is run through a rudimentary macro expansion to derive the <i>lockfile</i> path from the file to be locked. The following macros are available:  <pre>    %%  A real % sign
    %f  The full file path name
    %D  The directory where the file resides
    %F  The base name of the file
    %p  The process ID (PID)
    </pre> <p>The default is to use the locking extension, which itself is &quot;.lock&quot;, so it is as if the format used was &quot;%f.lock&quot;, but one could imagine things like &quot;/var/run/%F.%p&quot;, i.e. the <i>lockfile</i> does not necessarily lie besides the locked file (which could even be missing).</p> <p>When locking, the locking format can be specified to supersede the object configuration itself.</p> </dd> 
<dt><i>hold</i></dt> 
<dd>Maximum amount of seconds we may hold a lock. Past that amount of time, an existing <i>lockfile</i> is removed, being taken for a stale lock. Default is 3600 seconds. Specifying 0 prevents any forced unlocking.</dd> 
<dt><i>max</i></dt> 
<dd>Amount of times we retry locking when the file is busy, sleeping <i>delay</i> seconds between attempts. Defaults to 30.</dd> 
<dt><i>nfs</i></dt> 
<dd>A boolean flag, false by default. Setting it to true means we could lock over NFS and therefore the hostname must be included along with the process ID in the stamp written to the lockfile.</dd> 
<dt><i>stale</i></dt> 
<dd>A boolean flag, false by default. When set to true, we attempt to detect stale locks and break them if necessary.</dd> 
<dt><i>wafter</i></dt> 
<dd>Stands for <i>warn after</i>. It is the number of seconds past the first warning during locking time after which a new warning should be emitted. See <i>warn</i> and <i>wmin</i> below. Default is 20.</dd> 
<dt><i>warn</i></dt> 
<dd>A boolean flag, true by default. To suppress any warning, set it to false.</dd> 
<dt><i>wfunc</i></dt> 
<dd>A function pointer to dereference when a warning is to be issued. By default, it redirects to the <b>logwarn()</b> routine if you have Log::Agent installed, to Perl's <b>warn()</b> function otherwise. <p>You may set it explicitly to &quot;\&amp;LockFile::Simple::core_warn&quot; to force the use of Perl's <b>warn()</b> function, or to &quot;undef&quot; to suppress logging.</p> </dd> 
<dt><i>wmin</i></dt> 
<dd>The minimal amount of time when waiting for a lock after which a first warning must be emitted, if <i>warn</i> is true. After that, a warning will be emitted every <i>wafter</i> seconds. Defaults to 15.</dd>
</dl>
<p>Each of those configuration attributes can be queried on the object directly:</p>

<pre>    $obj = LockFile::Simple-&gt;make(-nfs =&gt; 1);
    $on_nfs = $obj-&gt;nfs;
</pre>
<p>Those are pure query routines, i.e. you cannot say:</p>

<pre>    $obj-&gt;nfs(0);                  # WRONG
    $obj-&gt;configure(-nfs =&gt; 0);    # Right
</pre>
<p>to turn of the NFS attribute. That is because my OO background chokes at having querying functions with side effects.</p> <h2>INTERFACE</h2>
<p>The OO interface documented below specifies the signature and the semantics of the operations. Only the &quot;lock&quot;, &quot;trylock&quot; and &quot;unlock&quot; operation can be imported and used via a non-OO interface, with the exact same signature nonetheless.</p>
<p>The interface contains all the attribute querying routines, one for each configuration parmeter documented in the <b>CUSTOMIZING</b> section above, plus, in alphabetical order:</p>
<dl> 
<dt>configure(<i>-key =&gt; value, -key2 =&gt; value2, ...</i>)</dt> 
<dd>Change the specified configuration parameters and silently ignore the invalid ones.</dd> 
<dt>lock(<i>file</i>, <i>format</i>)</dt> 
<dd>Attempt to lock the file, using the optional locking <i>format</i> if specified, otherwise using the default <i>format</i> scheme configured in the object, or by simply appending the <i>ext</i> extension to the file. <p>If the file is already locked, sleep <i>delay</i> seconds before retrying, repeating try/sleep at most <i>max</i> times. If warning is configured, a first warning is emitted after waiting for <i>wmin</i> seconds, and then once every <i>wafter</i> seconds, via the <i>wfunc</i> routine.</p> <p>Before the first attempt, and if <i>hold</i> is non-zero, any existing <i>lockfile</i> is checked for being too old, and it is removed if found to be stale. A warning is emitted via the <i>wfunc</i> routine in that case, if allowed.</p> <p>Likewise, if <i>stale</i> is non-zero, a check is made to see whether any locking process is still around (only if the lock holder is on the same machine when NFS locking is configured). Should the locking process be dead, the <i>lockfile</i> is declared stale and removed.</p> <p>Returns a lock handle if the file has been successfully locked, which does not necessarily needs to be kept around. For instance:</p>  <pre>    $obj-&gt;lock('ppp', '/var/run/ppp.%p');
    &lt;do some work&gt;
    $obj-&gt;unlock('ppp');
    </pre> <p>or, using OO programming:</p>  <pre>    my $lock = $obj-&gt;lock('ppp', '/var/run/ppp.%p') ||;
        die &quot;Can't lock for ppp\n&quot;;
    &lt;do some work&gt;
    $lock-&gt;relase;   # The only method defined for a lock handle
    </pre> <p>i.e. you don't even have to know which file was locked to release it, since there is a lock handle right there that knows enough about the lock parameters.</p> </dd> 
<dt>lockfile(<i>file</i>, <i>format</i>)</dt> 
<dd>Simply compute the path of the <i>lockfile</i> that would be used by the <i>lock</i> procedure if it were passed the same parameters.</dd> 
<dt>make(<i>-key =&gt; value, -key2 =&gt; value2, ...</i>)</dt> 
<dd>The creation routine for the simple lock object. Returns a blessed hash reference.</dd> 
<dt>trylock(<i>file</i>, <i>format</i>)</dt> 
<dd>Same as <i>lock</i> except that it immediately returns false and does not sleep if the to-be-locked file is busy, i.e. already locked. Any stale locking file is removed, as <i>lock</i> would do anyway. <p>Returns a lock hande if the file has been successfully locked.</p> </dd> 
<dt>unlock(<i>file</i>)</dt> 
<dd>Unlock the <i>file</i>.</dd>
</dl> <h2>BUGS</h2>
<p>The algorithm is not bullet proof. It's only reasonably safe. Don't bet the integrity of a mission-critical database on it though.</p>
<p>The <b>sysopen()</b> call should probably be used with the &quot;O_EXCL|O_CREAT&quot; flags to be on the safer side. Still, over NFS, this is not an atomic operation anyway.</p>
<p><b>BEWARE</b>: there is a race condition between the time we decide a lock is stale or too old and the time we unlink it. Don't use &quot;-stale&quot; and set &quot;-hold&quot; to 0 if you can't bear with that idea, but recall that this race only happens when something is already wrong. That does not make it right, nonetheless. ;-)</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi <i>&lt;Raphael_Manfredi@pobox.com&gt;</i></p> <h2>SEE ALSO</h2>
<p><b>File::Flock</b>(3).</p>

---
title: "IPC::Shareable(3)"
name: "ipc-shareable"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-shareable/"
description: "IPC::Shareable – Use shared memory backed variables across processes"
---

<p>IPC::Shareable – Use shared memory backed variables across processes</p> <h2>SYNOPSIS</h2>
<pre><code>    use IPC::Shareable qw(:lock);
    my $href = IPC::Shareable-&gt;new(%options);
    # ...or
    tie SCALAR, 'IPC::Shareable', OPTIONS;
    tie ARRAY,  'IPC::Shareable', OPTIONS;
    tie HASH,   'IPC::Shareable', OPTIONS;
    tied(VARIABLE)-&gt;lock;
    tied(VARIABLE)-&gt;unlock;
    tied(VARIABLE)-&gt;lock(LOCK_SH|LOCK_NB)
        or print "Resource unavailable\n";
    my $segment   = tied(VARIABLE)-&gt;seg;
    my $semaphore = tied(VARIABLE)-&gt;sem;
    tied(VARIABLE)-&gt;remove;
    IPC::Shareable::clean_up;
    IPC::Shareable::clean_up_all;
    IPC::Shareable::clean_up_protected;
    # Ensure only one instance of a script can be run at any time
    IPC::Shareable-&gt;singleton('UNIQUE SCRIPT LOCK STRING');
    # Get the actual IPC::Shareable tied object
    my $knot = tied(VARIABLE); # Dereference first if using a tied reference</code></pre><h2>DESCRIPTION</h2>
<p>IPC::Shareable allows you to tie a variable to shared memory making it easy to share the contents of that variable with other Perl processes and scripts.</p>
<p>Scalars, arrays, hashes and even objects can be tied. The variable being tied may contain arbitrarily complex data structures - including references to arrays, hashes of hashes, etc.</p>
<p>The association between variables in distinct processes is provided by GLUE (aka &quot;key&quot;). This is any arbitrary string or integer that serves as a common identifier for data across process space. Hence the statement:</p>

<pre>    tie my $scalar, 'IPC::Shareable', { key =&gt; 'GLUE STRING', create =&gt; 1 };
</pre>
<p>...in program one and the statement</p>

<pre>    tie my $variable, 'IPC::Shareable', { key =&gt; 'GLUE STRING' };
</pre>
<p>...in program two will create and bind $scalar the shared memory in program one and bind it to $variable in program two.</p>
<p>There is no pre-set limit to the number of processes that can bind to data; nor is there a pre-set limit to the complexity of the underlying data of the tied variables. The amount of data that can be shared within a single bound variable is limited by the system's maximum size for a shared memory segment (the exact value is system-dependent).</p>
<p>The bound data structures are all linearized (using Raphael Manfredi's Storable module or optionally JSON) before being slurped into shared memory. Upon retrieval, the original format of the data structure is recovered. Semaphore flags can be used for locking data between competing processes.</p> <h2>OPTIONS</h2>
<p>Options are specified by passing a reference to a hash as the third argument to the &quot;tie()&quot; function that enchants a variable.</p>
<p>The following fields are recognized in the options hash:</p> <h3>key</h3>
<p><b>key</b> is the GLUE that is a direct reference to the shared memory segment that's to be tied to the variable.</p>
<p>If this option is missing, we'll default to using &quot;IPC_PRIVATE&quot;. This default key will not allow sharing of the variable between processes.</p>
<p>Default: <b>IPC_PRIVATE</b></p> <h3>create</h3>
<p><b>create</b> is used to control whether the process creates a new shared memory segment or not. If <b>create</b> is set to a true value, IPC::Shareable will create a new binding associated with GLUE as needed. If <b>create</b> is false, IPC::Shareable will not attempt to create a new shared memory segment associated with GLUE. In this case, a shared memory segment associated with GLUE must already exist or we'll &quot;croak()&quot;.</p>
<p>Defult: <b>false</b></p> <h3>exclusive</h3>
<p>If <b>exclusive</b> field is set to a true value, we will &quot;croak()&quot; if the data binding associated with GLUE already exists. If set to a false value, calls to &quot;tie()&quot; will succeed even if a shared memory segment associated with GLUE already exists.</p>
<p>See &quot;graceful&quot; for a silent, non-exception exit if a second process attempts to obtain an in-use &quot;exclusive&quot; segment.</p>
<p>Default: <b>false</b></p> <h3>graceful</h3>
<p>If <b>exclusive</b> is set to a true value, we normally &quot;croak()&quot; if a second process attempts to obtain the same shared memory segment. Set <b>graceful</b> to true and we'll &quot;exit&quot; silently and gracefully. This option does nothing if &quot;exclusive&quot; isn't set.</p>
<p>Useful for ensuring only a single process is running at a time.</p>
<p>Default: <b>false</b></p> <h3>warn</h3>
<p>When set to a true value, <b>graceful</b> will output a warning if there are process collisions.</p>
<p>Default: <b>false</b></p> <h3>mode</h3>
<p>The <b>mode</b> argument is an octal number specifying the access permissions when a new data binding is being created. These access permission are the same as file access permissions in that 0666 is world readable, 0600 is readable only by the effective UID of the process creating the shared variable, etc.</p>
<p>Default: <b>0666</b> (world read and writeable)</p> <h3>size</h3>
<p>This field may be used to specify the size of the shared memory segment allocated.</p>
<p>The maximum size we allow by default is ~1GB. See the &quot;limit&quot; option to override this default.</p>
<p>Default: &quot;IPC::Shareable::SHM_BUFSIZ()&quot; (ie. <b>65536</b>)</p> <h3>protected</h3>
<p>If set, the &quot;clean_up()&quot; and &quot;clean_up_all()&quot; routines will not remove the segments or semaphores related to the tied object.</p>
<p>Set this to a specific integer so we can pass the value to any child objects created under the main one.</p>
<p>To clean up protected objects, call &quot;(tied %object)-&gt;clean_up_protected(integer)&quot;, where 'integer' is the value you set the &quot;protected&quot; option to. You can call this cleanup routine in the script you created the segment, or anywhere else, at any time.</p>
<p>Default: <b>0</b></p> <h3>limit</h3>
<p>This field will allow you to set a segment size larger than the default maximum which is 1,073,741,824 bytes (approximately 1 GB). If set, we will &quot;croak()&quot; if a size specified is larger than the maximum. If it's set to a false value, we'll &quot;croak()&quot; if you send in a size larger than the total system RAM.</p>
<p>Default: <b>true</b></p> <h3>destroy</h3>
<p>If set to a true value, the shared memory segment underlying the data binding will be removed when the process that initialized the shared memory segment exits (gracefully)[1].</p>
<p>Only those memory segments that were created by the current process will be removed.</p>
<p>Use this option with care. In particular you should not use this option in a program that will fork after binding the data. On the other hand, shared memory is a finite resource and should be released if it is not needed.</p>
<p><b>NOTE</b>: If the segment was created with its &quot;protected&quot; attribute set, it will not be removed upon program completion, even if &quot;destroy&quot; is set.</p>
<p>Default: <b>false</b></p> <h3>tidy</h3>
<p>For long running processes, set this to a true value to clean up unneeded segments from nested data structures. Comes with a slight performance hit.</p>
<p>Default: <b>false</b></p> <h3>serializer</h3>
<p>By default, we use Storable as the data serializer when writing to or reading from the shared memory segments we create. For cross-platform and cross-language purposes, you can optionally use JSON for this task.</p>
<p>Send in either &quot;json&quot; or &quot;storable&quot; as the value to use the respective serializer.</p>
<p>Default: <b>storable</b></p> <h3>Default Option Values</h3>
<p>Default values for options are:</p>

<pre>    key         =&gt; IPC_PRIVATE, # 0
    create      =&gt; 0,
    exclusive   =&gt; 0,
    mode        =&gt; 0666,
    size        =&gt; IPC::Shareable::SHM_BUFSIZ(), # 65536
    protected   =&gt; 0,
    limit       =&gt; 1,
    destroy     =&gt; 0,
    graceful    =&gt; 0,
    warn        =&gt; 0,
    tidy        =&gt; 0,
    serializer  =&gt; 'storable',
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates and returns a reference to a hash backed by shared memory.</p>

<pre>    my $href = IPC::Shareable-&gt;new(key =&gt; &quot;testing&quot;, create =&gt; 1);
    $href=&gt;{a} = 1;
    # Call tied() on the dereferenced variable to access object methods
    # and information
    tied(%$href)-&gt;ipcs;
</pre>
<p>Parameters:</p>
<p>Hash, Optional: See the &quot;OPTIONS&quot; section for a list of all available options. Most often, you'll want to send in the <b>key</b> and <b>create</b> options.</p>
<p>It is possible to get a reference to an array or scalar as well. Simply send in either &quot;var = &gt; 'ARRAY'&quot; or &quot;var =&gt; 'SCALAR'&quot; to do so.</p>
<p>Return: A reference to a hash (or array or scalar) which is backed by shared memory.</p> <h3>singleton($glue, $warn)</h3>
<p>Class method that ensures that only a single instance of a script can be run at any given time.</p>
<p>Parameters:</p>

<pre>    $glue
</pre>
<p>Mandatory, String: The key/glue that identifies the shared memory segment.</p>

<pre>    $warn
</pre>
<p>Optional, Bool: Send in a true value to have subsequent processes throw a warning that there's been a shared memory violation and that it will exit.</p>
<p>Default: <b>false</b></p> <h3>ipcs</h3>
<p>Returns the number of instantiated shared memory segments that currently exist on the system. This isn't precise; it simply does a &quot;wc -l&quot; line count on your system's &quot;ipcs -m&quot; call. It is guaranteed though to produce reliable results.</p>
<p>Return: Integer</p> <h3>lock($flags)</h3>
<p>Obtains a lock on the shared memory. $flags specifies the type of lock to acquire. If $flags is not specified, an exclusive read/write lock is obtained. Acceptable values for $flags are the same as for the &quot;flock()&quot; system call.</p>
<p>Returns &quot;true&quot; on success, and &quot;undef&quot; on error. For non-blocking calls (see below), the method returns 0 if it would have blocked.</p>
<p>Obtain an exclusive lock like this:</p>

<pre>        tied(%var)-&gt;lock(LOCK_EX); # same as default
</pre>
<p>Only one process can hold an exclusive lock on the shared memory at a given time.</p>
<p>Obtain a shared (read) lock:</p>

<pre>        tied(%var)-&gt;lock(LOCK_SH);
</pre>
<p>Multiple processes can hold a shared (read) lock at a given time. If a process attempts to obtain an exclusive lock while one or more processes hold shared locks, it will be blocked until they have all finished.</p>
<p>Either of the locks may be specified as non-blocking:</p>

<pre>        tied(%var)-&gt;lock( LOCK_EX|LOCK_NB );
        tied(%var)-&gt;lock( LOCK_SH|LOCK_NB );
</pre>
<p>A non-blocking lock request will return 0 if it would have had to wait to obtain the lock.</p>
<p>Note that these locks are advisory (just like flock), meaning that all cooperating processes must coordinate their accesses to shared memory using these calls in order for locking to work. See the &quot;flock()&quot; call for details.</p>
<p>Locks are inherited through forks, which means that two processes actually can possess an exclusive lock at the same time. Don't do that.</p>
<p>The constants &quot;LOCK_EX&quot;, &quot;LOCK_SH&quot;, &quot;LOCK_NB&quot;, and &quot;LOCK_UN&quot; are available for import using any of the following export tags:</p>

<pre>        use IPC::Shareable qw(:lock);
        use IPC::Shareable qw(:flock);
        use IPC::Shareable qw(:all);
</pre>
<p>Or, just use the flock constants available in the Fcntl module.</p>
<p>See &quot;LOCKING&quot; for further details.</p> <h3>unlock</h3>
<p>Removes a lock. Takes no parameters, returns &quot;true&quot; on success.</p>
<p>This is equivalent of calling &quot;shlock(LOCK_UN)&quot;.</p>
<p>See &quot;LOCKING&quot; for further details.</p> <h3>seg</h3>
<p>Called on either the tied variable or the tie object, returns the shared memory segment object currently in use.</p> <h3>sem</h3>
<p>Called on either the tied variable or the tie object, returns the semaphore object related to the memory segment currently in use.</p> <h3>attributes</h3>
<p>Retrieves the list of attributes that drive the IPC::Shareable object.</p>
<p>Parameters:</p>

<pre>    $attribute
</pre>
<p>Optional, String: The name of the attribute. If sent in, we'll return the value of this specific attribute. Returns &quot;undef&quot; if the attribute isn't found.</p>
<p>Attributes are the &quot;OPTIONS&quot; that were used to create the object.</p>
<p>Returns: A hash reference of all attributes if $attributes isn't sent in, the value of the specific attribute if it is.</p> <h3>global_register</h3>
<p>Returns a hash reference of hashes of all in-use shared memory segments across all processes. The key is the memory segment ID, and the value is the segment and semaphore objects.</p> <h3>process_register</h3>
<p>Returns a hash reference of hashes of all in-use shared memory segments created by the calling process. The key is the memory segment ID, and the value is the segment and semaphore objects.</p> <h2>LOCKING</h2>
<p>IPC::Shareable provides methods to implement application-level advisory locking of the shared data structures. These methods are called &quot;lock()&quot; and &quot;unlock()&quot;. To use them you must first get the object underlying the tied variable, either by saving the return value of the original call to &quot;tie()&quot; or by using the built-in &quot;tied()&quot; function.</p>
<p>To lock and subsequently unlock a variable, do this:</p>

<pre>    my $knot = tie my %hash, 'IPC::Shareable', { %options };
    $knot-&gt;lock;
    $hash{a} = 'foo';
    $knot-&gt;unlock;
</pre>
<p>or equivalently, if you've decided to throw away the return of &quot;tie()&quot;:</p>

<pre>    tie my %hash, 'IPC::Shareable', { %options };
    tied(%hash)-&gt;lock;
    $hash{a} = 'foo';
    tied(%hash)-&gt;unlock;
</pre>
<p>This will place an exclusive lock on the data of $scalar. You can also get shared locks or attempt to get a lock without blocking.</p>
<p>IPC::Shareable makes the constants &quot;LOCK_EX&quot;, &quot;LOCK_SH&quot;, &quot;LOCK_UN&quot;, and &quot;LOCK_NB&quot; exportable to your address space with the export tags &quot;:lock&quot;, &quot;:flock&quot;, or &quot;:all&quot;. The values should be the same as the standard &quot;flock&quot; option arguments.</p>

<pre>    if (tied(%hash)-&gt;lock(LOCK_SH|LOCK_NB)){
        print &quot;The value is $hash{a}\n&quot;;
        tied(%hash)-&gt;unlock;
    } else {
        print &quot;Another process has an exclusive lock.\n&quot;;
    }
</pre>
<p>If no argument is provided to &quot;lock&quot;, it defaults to &quot;LOCK_EX&quot;.</p>
<p>There are some pitfalls regarding locking and signals about which you should make yourself aware; these are discussed in &quot;NOTES&quot;.</p>
<p>Note that in the background, we perform lock optimization when reading and writing to the shared storage even if the advisory locks aren't being used.</p>
<p>Using the advisory locks can speed up processes that are doing several writes/ reads at the same time.</p> <h2>DESTRUCTION</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) will destroy the object underlying a tied variable when then tied variable goes out of scope. Unfortunately for IPC::Shareable, this may not be desirable: other processes may still need a handle on the relevant shared memory segment.</p>
<p>IPC::Shareable therefore provides several options to control the timing of removal of shared memory segments.</p> <h3>destroy Option</h3>
<p>As described in &quot;OPTIONS&quot;, specifying the <b>destroy</b> option when &quot;tie()&quot;ing a variable coerces IPC::Shareable to remove the underlying shared memory segment when the process calling &quot;tie()&quot; exits gracefully.</p>
<p><b>NOTE</b>: The destruction is handled in an &quot;END&quot; block. Only those memory segments that are tied to the current process will be removed.</p>
<p><b>NOTE</b>: If the segment was created with its &quot;protected&quot; attribute set, it will not be removed in the &quot;END&quot; block, even if &quot;destroy&quot; is set.</p> <h3>remove</h3>
<pre>    tied($var)-&gt;remove;
    # or
    $knot-&gt;remove;
</pre>
<p>Calling &quot;remove()&quot; on the object underlying a &quot;tie()&quot;d variable removes the associated shared memory segments. The segment is removed irrespective of whether it has the <b>destroy</b> option set or not and irrespective of whether the calling process created the segment.</p> <h3>clean_up</h3>
<pre>    IPC::Shareable-&gt;clean_up;
    # or
    tied($var)-&gt;clean_up;
    # or
    $knot-&gt;clean_up;
</pre>
<p>This is a class method that provokes IPC::Shareable to remove all shared memory segments created by the process. Segments not created by the calling process are not removed.</p>
<p>This method will not clean up segments created with the &quot;protected&quot; option.</p> <h3>clean_up_all</h3>
<pre>    IPC::Shareable-&gt;clean_up_all;
    # or
    tied($var)-&gt;clean_up_all;
    # or
    $knot-&gt;clean_up_all
</pre>
<p>This is a class method that provokes IPC::Shareable to remove all shared memory segments encountered by the process. Segments are removed even if they were not created by the calling process.</p>
<p>This method will not clean up segments created with the &quot;protected&quot; option.</p> <h3>clean_up_protected($protect_key)</h3>
<p>If a segment is created with the &quot;protected&quot; option, it, nor its children will be removed during calls of &quot;clean_up()&quot; or &quot;clean_up_all()&quot;.</p>
<p>When setting &quot;protected&quot;, you specified a lock key integer. When calling this method, you must send that integer in as a parameter so we know which segments to clean up.</p>

<pre>    my $protect_key = 93432;
    IPC::Shareable-&gt;clean_up_protected($protect_key);
    # or
    tied($var)-&gt;clean_up_protected($protect_key;
    # or
    $knot-&gt;clean_up_protected($protect_key)
</pre>
<p>Parameters:</p>

<pre>    $protect_key
</pre>
<p>Mandatory, Integer: The integer protect key you assigned wit the &quot;protected&quot; option</p> <h2>RETURN VALUES</h2>
<p>Calls to &quot;tie()&quot; that try to implement IPC::Shareable will return an instance of &quot;IPC::Shareable&quot; on success, and &quot;undef&quot; otherwise.</p> <h2>AUTHOR</h2>
<p>Benjamin Sugars &lt;bsugars@canoe.ca&gt;</p> <h2>MAINTAINED BY</h2>
<p>Steve Bertrand &lt;steveb@cpan.org&gt;</p> <h2>NOTES</h2> <h3>Footnotes from the above sections</h3>
<dl> 
<dt>1.</dt> 
<dd>If the process has been smoked by an untrapped signal, the binding will remain in shared memory. If you're cautious, you might try:  <pre> $SIG{INT} = \&amp;catch_int;
 sub catch_int {
     die;
 }
 ...
 tie $variable, IPC::Shareable, { key =&gt; 'GLUE', create =&gt; 1, 'destroy' =&gt; 1 };
    </pre> <p>which will at least clean up after your user hits CTRL-C because IPC::Shareable's END method will be called. Or, maybe you'd like to leave the binding in shared memory, so subsequent process can recover the data...</p> </dd>
</dl> <h3>General Notes</h3>
<dl> 
<dt>o</dt> 
<dd>When using &quot;lock()&quot; to lock a variable, be careful to guard against signals. Under normal circumstances, &quot;IPC::Shareable&quot;'s &quot;END&quot; method unlocks any locked variables when the process exits. However, if an untrapped signal is received while a process holds an exclusive lock, &quot;END&quot; will not be called and the lock may be maintained even though the process has exited. If this scares you, you might be better off implementing your own locking methods. <p>One advantage of using &quot;flock&quot; on some known file instead of the locking implemented with semaphores in &quot;IPC::Shareable&quot; is that when a process dies, it automatically releases any locks. This only happens with &quot;IPC::Shareable&quot; if the process dies gracefully.</p> <p>The alternative is to attempt to account for every possible calamitous ending for your process (robust signal handling in Perl is a source of much debate, though it usually works just fine) or to become familiar with your system's tools for removing shared memory and semaphores. This concern should be balanced against the significant performance improvements you can gain for larger data structures by using the locking mechanism implemented in IPC::Shareable.</p> </dd> 
<dt>o</dt> 
<dd>There is a program called &quot;ipcs&quot;(1/8) (and &quot;ipcrm&quot;(1/8)) that is available on at least Solaris and Linux that might be useful for cleaning moribund shared memory segments or semaphore sets produced by bugs in either IPC::Shareable or applications using it. <p>Examples:</p>  <pre>    # List all semaphores and memory segments in use on the system
    ipcs -a
    # List all memory segments and semaphores along with each one's associated process ID
    ipcs -ap
    # List just the shared memory segments
    ipcs -m
    # List the details of an individual memory segment
    ipcs -i 12345678
    # Remove *all* semaphores and memory segments
    ipcrm -a
    </pre> </dd> 
<dt>o</dt> 
<dd>This version of IPC::Shareable does not understand the format of shared memory segments created by versions prior to 0.60. If you try to tie to such segments, you will get an error. The only work around is to clear the shared memory segments and start with a fresh set.</dd> 
<dt>o</dt> 
<dd>Iterating over a hash causes a special optimization if you have not obtained a lock (it is better to obtain a read (or write) lock before iterating over a hash tied to IPC::Shareable, but we attempt this optimization if you do not). <p>For tied hashes, the &quot;fetch&quot;/&quot;thaw&quot; operation is performed when the first key is accessed. Subsequent key and and value accesses are done without accessing shared memory. Doing an assignment to the hash or fetching another value between key accesses causes the hash to be replaced from shared memory. The state of the iterator in this case is not defined by the Perl documentation. Caveat Emptor.</p> </dd>
</dl> <h2>CREDITS</h2>
<p>Thanks to all those with comments or bug fixes, especially</p>

<pre>    Maurice Aubrey      &lt;maurice@hevanet.com&gt;
    Stephane Bortzmeyer &lt;bortzmeyer@pasteur.fr&gt;
    Doug MacEachern     &lt;dougm@telebusiness.co.nz&gt;
    Robert Emmery       &lt;roberte@netscape.com&gt;
    Mohammed J. Kabir   &lt;kabir@intevo.com&gt;
    Terry Ewing         &lt;terry@intevo.com&gt;
    Tim Fries           &lt;timf@dicecorp.com&gt;
    Joe Thomas          &lt;jthomas@women.com&gt;
    Paul Makepeace      &lt;Paul.Makepeace@realprogrammers.com&gt;
    Raphael Manfredi    &lt;Raphael_Manfredi@pobox.com&gt;
    Lee Lindley         &lt;Lee.Lindley@bigfoot.com&gt;
    Dave Rolsky         &lt;autarch@urth.org&gt;
    Steve Bertrand      &lt;steveb@cpan.org&gt;
</pre> <h2>SEE ALSO</h2>
<p>perltie, Storable, &quot;shmget&quot;, &quot;ipcs&quot;, &quot;ipcrm&quot; and other SysV IPC manual pages.</p>

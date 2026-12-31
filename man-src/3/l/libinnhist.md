---

title: "libinnhist(3)"
name: "libinnhist"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libinnhist/"
description: "his – routines for managing INN history"
---

<p>his – routines for managing INN history</p> <h2>SYNOPSIS</h2>
<pre><code>    #include &lt;inn/history.h&gt;
    struct history;
    struct token;
    struct histstats {
        int hitpos;
        int hitneg;
        int misses;
        int dne;
    };
    #define HIS_RDONLY ...
    #define HIS_RDWR ...
    #define HIS_CREAT ...
    #define HIS_ONDISK ...
    #define HIS_INCORE ...
    #define HIS_MMAP ...
    enum {
        HISCTLG_PATH,
        HISCTLS_PATH,
        HISCTLS_SYNCCOUNT,
        HISCTLS_NPAIRS,
        HISCTLS_IGNOREOLD,
        HISCTLS_STATINTERVAL
    };
    struct history *HISopen(const char *path, const char *method,
                            int flags);
    bool HISclose(struct history *history);
    bool HISsync(struct history *history);
    void HISsetcache(struct history *history, size_t size);
    bool HISlookup(struct history *history, const char *key,
                   time_t *arrived, time_t *posted, time_t *expires,
                   TOKEN *token);
    bool HIScheck(struct history *history, const char *key);
    bool HISwrite(struct history *history, const char *key,
                  time_t arrived, time_t posted, time_t expires,
                  const TOKEN *token);
    bool HISremember(struct history *history, const char *key,
                     time_t arrived, time_t posted);
    bool HISreplace(struct history *history, const char *key,
                    time_t arrived, time_t posted, time_t expires,
                    const TOKEN *token);
    bool HISexpire(struct history *history, const char *path,
                   const char *reason, bool writing, void *cookie,
                   time_t threshold,
                   bool (*exists)(void *cookie, time_t arrived,
                                  time_t posted, time_t expires,
                                  const TOKEN *token));
    bool HISwalk(struct history *history, const char *reason,
                 void *cookie,
                 bool (*callback)(void *cookie, const HASH *hash,
                                  time_t arrived, time_t posted,
                                  time_t expires,
                                  const TOKEN *token));
    struct histstats HISstats(struct history *history);
    const char *HISerror(struct history *history);
    bool HISctl(struct history *history, int request, void *val);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide access to the INN history database. They maintain key/value pairs in an opaque database whilst providing for expiry of outdated information.</p>
<p>The history structure is an opaque handle returned from HISopen.</p>
<p>The <b>HISopen</b> function opens the history file designated by <i>path</i> using the mode <i>flags</i> using the specified <i>method</i>. <i>flags</i> may be <b>HIS_RDONLY</b> to indicate that read-only access to the history database is desired, or <b>HIS_RDWR</b> for read/write access. History methods are defined at build time; the history method currently available is &quot;hisv6&quot;. On success a newly initialised history handle is returned, or <b>NULL</b> on failure.</p>
<p><b>HIS_ONDISK</b>, <b>HIS_INCORE</b> and <b>HIS_MMAP</b> may be logically ORed into <i>flags</i> to provide a hint to the underlying history manager as to how it should handle its data files; <b>HIS_ONDISK</b> indicates that the caller would like as much of the data to be kept on disk (and out of memory), <b>HIS_INCORE</b> indicates that the data files should be kept in main memory where possible and <b>HIS_MMAP</b> that the files should be mmap()ed into the processes address space. <b>HIS_INCORE</b> is typically used where a mass rebuild of the history database is being performed; the underlying history manager may assume that the caller will call <b>HISsync</b>() to sync the data files to disk.</p>
<p>The <b>HIS_CREAT</b> flag indicates that the history database should be initialised as new; if any options which affect creation of the database need to be set an anonymous history handle should be created by calling <b>HISopen</b> with <i>path</i> set to <b>NULL</b>, any options set using <b>HISctl</b>, then the database opened by calling <b>HISctl</b> with <b>HISCTLS_PATH</b>.</p>
<p>The <b>HISclose</b> function closes the handle <i>history</i> and deallocates any resources associated with it. It returns <b>false</b> on failure or <b>true</b> on success.</p>
<p>The <b>HISsync</b> function synchronises any outstanding transactions associated with <i>history</i> to disk.</p>
<p><b>HISsetcache</b> associates a cache used for speeding up HIScheck with <i>history</i>. The cache will occupy approximately <i>size</i> bytes.</p>
<p><b>HISlookup</b> retrieves a token from <i>history</i> based on the passed <i>key</i> (normally the Message-ID). If no entry with an associated token can be found, <b>HISlookup</b> will return <b>false</b>. If a token is found <i>arrived</i>, <i>expires</i>, and <i>posted</i> are filled in with the message arrival, expiry, and posting times respectively (or zero, if the time component is not available), in addition to <i>token</i> being set to the retrieved token and a function return value of <b>true</b>. Any of arrived, expires, posted, or token may be <b>NULL</b> in which case that component is not returned to the caller, without affecting the return value.</p>
<p><b>HIScheck</b> checks the database <i>history</i> for <i>key</i> (normally the Message-ID); if <i>key</i> has previously been set via <b>HISwrite</b>, <b>HIScheck</b> returns <b>true</b>, else <b>false</b>.</p>
<p><b>HISwrite</b> writes a new entry to the database <i>history</i> associated with <i>key</i>. <i>arrived</i>, <i>posted</i>, and <i>expired</i> specify the arrival, posting, and expiry time respectively; <i>posted</i> and <i>expired</i> may be specified as &lt;= 0 in which case that component shall be treated as absent in the database. <i>token</i> is associated with the specified <i>key</i>. <b>HISwrite</b> returns <b>true</b> on success, or <b>false</b> on failure. The behaviour when <i>key</i> is not unique with respect to the existing entries in <i>history</i> is unspecified.</p>
<p><b>HISremember</b> writes a new entry to the database <i>history</i> associated with <i>key</i>, merely remembering that this <i>key</i> has been seen, together with its arrival time <i>arrived</i> and also its posting time <i>posted</i>, if known. (Otherwise, its posting time may be specified as &lt;= 0 in case it is absent.) <b>HISremember</b> returns <b>true</b> on success, or <b>false</b> on failure. The behaviour when <i>key</i> is not unique with respect to the existing entries in <i>history</i> is unspecified.</p>
<p><b>HISreplace</b> replaces an existing entry in the database <i>history</i>, associated with <i>key</i>. <i>arrived</i>, <i>posted</i>, <i>expired</i> specify the arrival, posting and expiry time respectively; <i>posted</i> and <i>expired</i> may be specified as &lt;= 0 in which case that component shall be treated as absent in the database. <i>token</i> is associated with the specified <i>key</i>; if <b>NULL</b> then the history database merely remembers that this <i>key</i> has been seen, together with its arrival time. <b>HISreplace</b> returns <b>true</b> on success, or <b>false</b> on failure.</p>
<p><b>HISexpire</b> expires the history database associated with <i>history</i>, creating a new, replacement, database in the same location if <i>path</i> is <b>NULL</b>, or in <i>path</i> if not <b>NULL</b>; if <i>path</i> is not <b>NULL</b> then the replacement of the old history database with the new one is assumed to be performed out of band by the caller. The <i>writing</i> flag is normally passed as <b>true</b>, if you wish to inhibit writing of the new database (and so merely see the callbacks), <i>writing</i> may be set <b>false</b>.</p>
<p>If the underlying history mechanism needs to pause the server, the <i>reason</i> string is used as the argument to the `ctlinnd pause' command, and as such the server should be reserved by the caller prior to calling <b>HISexpire</b>; if the caller wishes to inhibit pausing of the server, passing <b>NULL</b> will achieve this. If <i>reason</i> is not <b>NULL</b>, then on successful return from <b>HISexpire</b> the server will be left paused and the caller should unpause it.</p>
<p>The history database is scanned and entries with an associated storage token are passed to the discrimination function <i>exists</i>.</p>
<p>If <i>exists</i>() returns <b>false</b> it indicates that stored entity associated with token is no longer available (or no longer required), and therefore the associated history entry may be expired once it meets the <i>threshold</i> constraint. If <i>exists</i>() returns <b>true</b> the entry is kept as-is in the newly expired history database.</p>
<p>The <i>exists</i> function is passed the arrival, posting and expiry times, in addition to the token associated with the entry. Note that posting and/or expiry may be zero, but that the token will never be <b>NULL</b> (such entries are handled solely via the threshold mechanism). The storage token passed to the discrimination function may be updated if required (for example, as might be needed by a hierarchical storage management implementation).</p>
<p>Entries in the database with a posting time less than <i>threshold</i> with no token associated with them are deleted from the database. In case the posting time is unknown, the arrival time is used instead.</p>
<p>The parameter <i>cookie</i> is passed to the discrimination function, and may be used for any purpose required by the caller.</p>
<p>If the discrimination function attempts to access the underlying database (for read or write) during the callback, the behaviour is unspecified.</p>
<p><b>HISwalk</b> provides an iteration function for the specified <i>history</i> database. For every entry in the history database, <i>callback</i> is invoked, passing the <i>cookie</i>, the message-ID <i>hash</i>, arrival, posting, and expiry times, in addition to the token associated with the entry. If the entry has no storage token (a remembered message-ID), <i>token</i> is <b>NULL</b>. If the <i>callback</i>() returns <b>false</b> the iteration is aborted and <b>HISwalk</b> returns <b>false</b> to the caller. Malformed history lines are silently skipped.</p>
<p>To process the entire database in the presence of a running server, <i>reason</i> may be passed; if this argument is not <b>NULL</b>, it is used as an an argument to the `ctlinnd (reserve|pause|go)' commands. If <i>reason</i> is <b>NULL</b> and the server is running, the behaviour of <b>HISwalk</b> is undefined.</p>
<p>If the callback function attempts to access the underlying database during the callback, the behaviour is unspecified.</p>
<p><b>HISstats</b> returns statistics on the history cache mechanism; given a handle <i>history</i>, the return value is a <i>struct histstats</i> detailing:</p>
<dl> 
<dt>&quot;hitpos&quot;</dt> 
<dd>The number of times an item was found directly in the cache and known to exist in the underlying history manager.</dd> 
<dt>&quot;hitneg&quot;</dt> 
<dd>The number of times an item was found directly in the cache and known not to exist in the underlying history manager.</dd> 
<dt>&quot;misses&quot;</dt> 
<dd>The number of times an item was not found directly in the cache, but on retrieval from the underlying history manager was found to exist.</dd> 
<dt>&quot;dne&quot;</dt> 
<dd>The number of times an item was not found directly in the cache, but on retrieval from the underlying history manager was found not to exist.</dd>
</dl>
<p>Note that the history cache is only checked by <b>HIScheck</b> and only affected by <b>HIScheck</b>, <b>HISwrite</b>, <b>HISremember</b> and <b>HISreplace</b>. Following a call to <b>HISstats</b> the history statistics associated with <i>history</i> are cleared.</p>
<p><b>HISerror</b> returns a string describing the most recent error associated with <i>history</i>; the format and content of these strings is history manager dependent. Note that on setting an error, the history API will call the <b>warn</b> function from <a href="/docs/linux/man/3-libinn/">libinn</a>(3).</p>
<p><b>HISctl</b> provides a control interface to the underlying history manager. The <i>request</i> argument determines the type of the request and the meaning of the <i>val</i> argument. The values for <i>request</i> are:</p>
<dl> 
<dt>&quot;HISCTLG_PATH&quot; (const char **)</dt> 
<dd>Get the base file path which the history handle represents. <i>val</i> should be a pointer to a location of type <b>const char *</b>. The result must not later be passed to <a href="/docs/linux/man/3-free/">free</a>(3).</dd> 
<dt>&quot;HISCTLS_PATH&quot; (const char *)</dt> 
<dd>Set the base file path which this history handle should use; typically this is used after an anonymous handle has been created using <b>HISopen(NULL, ...)</b>. <i>val</i> should be a value of type <b>const char</b> <b>*</b> and will be copied before being stored internally.</dd> 
<dt>&quot;HISCTLS_SYNCCOUNT&quot; (size_t *)</dt> 
<dd>Set an upper bound on how many history operations may be pending in core before being synced to permanent storage; <b>0</b> indicates unlimited. <i>val</i> should be a pointer to a value of type <b>size_t</b> and will not be modified by the call.</dd> 
<dt>&quot;HISCTLS_NPAIRS&quot; (size_t *)</dt> 
<dd>Set a hint to the to the underlying history manager as to how many entries there are expected to be in the history database; <b>0</b> indicates that an automatic or default sizing should be made. <i>val</i> should be a pointer to a value of type <b>size_t</b> and will not be modified by the call.</dd> 
<dt>&quot;HISCTLS_IGNOREOLD&quot; (bool *)</dt> 
<dd>Instruct the underlying history manager to ignore existing database when creating new ones; typically this option may be set to <b>true</b> if the administrator believes that the existing history database is corrupt and that ignoring it may help. <i>val</i> should be a pointer to a value of type <b>bool</b> and will not be modified by the call.</dd> 
<dt>&quot;HISCTLS_STATINTERVAL&quot; (time_t *)</dt> 
<dd>For the history v6 and tagged hash managers, set the interval, in seconds, between <a href="/docs/linux/man/2-stat/">stat</a>(2)s of the history files checking for replaced files (as happens during expire); this option is typically used by <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8) like applications. <i>val</i> should be a pointer to a value of type <b>time_t</b> and will not be modified by the call.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Alex Kiernan &lt;alexk@demon.net&gt; for InterNetNews 2.4.0.</p>

---

title: "libinn(3)"
name: "libinn"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libinn/"
description: "libinn – InterNetNews library routines"
---

<p>libinn – InterNetNews library routines</p> <h2>SYNOPSIS</h2>
<pre><code>    #include "inn/libinn.h"
    #define ISWHITE(c) ...
    /* Headers-related routines. */
    extern char *GenerateMessageID(char *domain);
    extern void HeaderCleanFrom(char *from);
    extern struct _DDHANDLE *DDstart(FILE *FromServer, FILE *ToServer);
    extern void DDcheck(struct _DDHANDLE *h, char *group);
    extern char *DDend(struct _DDHANDLE *h);
    /* Cancel-Lock routines. */
    extern bool gen_cancel_lock(const char *msgid, const char *username,
                                char **canbuff);
    extern bool gen_cancel_key(const char *hdrcontrol,
                               const char *hdrsupersedes,
                               const char *username, char **canbuff);
    extern bool verify_cancel_key(const char *c_key_header,
                                  const char *c_lock_header);
    /* Opening the active file on a client. */
    extern FILE *CAopen(FILE *FromServer, FILE *ToServer);
    extern FILE *CAlistopen(FILE *FromServer, FILE *ToServer,
                            const char *request);
    extern void CAclose(void);
    /* File locking. */
    enum inn_locktype
    {
        INN_LOCK_READ,
        INN_LOCK_WRITE,
        INN_LOCK_UNLOCK
    };
    extern bool inn_lock_file(int fd, enum inn_locktype type,
                              bool block);
    /* NNTP functions. */
    extern int NNTPlocalopen(FILE **FromServerp, FILE **ToServerp,
                             char *errbuff, size_t len);
    extern int NNTPremoteopen(int port, FILE **FromServerp,
                              FILE **ToServerp, char *errbuff,
                              size_t len);
    extern int NNTPconnect(const char *host, int port,
                           FILE **FromServerp, FILE **ToServerp,
                           char *errbuff, size_t len);
    extern int NNTPsendarticle(char *text, FILE *ToServer,
                               bool terminate);
    extern int NNTPsendpassword(char *server, FILE *FromServer,
                                FILE *ToServer);
    /* Hash functions. */
    typedef struct {
        char hash[16];
    } HASH;
    extern HASH HashMessageID(const char *MessageID);
    /* Other useful functions. */
    extern char *inn_getfqdn(const char *domain);
    extern char *GetModeratorAddress(FILE *FromServer, FILE *ToServer,
                                     char *group, char *moderatormailer);
    /* Miscellaneous. */
    extern int GetResourceUsage(double *usertime, double *systime);
    extern void Radix32(unsigned long value, char *buff);
    extern char *ReadInDescriptor(int fd, struct stat *Sbp);
    extern char *ReadInFile(const char *name, struct stat *Sbp);
    /* Reserving file descriptors. */
    extern bool fdreserve(int fdnum);
    extern FILE *Fopen(const char *name, const char *mode, int fdindex);
    extern int Fclose(FILE *fp);
    /* Determining, setting and checking the limit on open file
       descriptors. */
    extern int getfdlimit(void);
    extern int setfdlimit(unsigned int limit);
    extern bool isvalidfd(unsigned int fd);
    /* Setting or clearing file descriptor flags. */
    #include "inn/fdflag.h"
    bool fdflag_close_exec(int fd, bool flag);
    bool fdflag_nonblocking(socket_type fd, bool flag);</code></pre><h2>DESCRIPTION</h2>
<p><i>libinn</i> is a library of utility routines for manipulating Usenet articles and related data. The whole documentation of <i>libinn</i> routines is split into several specific man pages besides this one: libinn_clientlib(3), libinn_dbz(3), libinn_inndcomm(3), libinn_list(3), libinn_qio(3), libinn_tst(3) and libinn_uwildmat(3).</p> <h3>MACROS</h3>
<p>&quot;ISWHITE&quot; is a macro which tests whether its char argument is a space or a tabulation.</p> <h3>HEADERS-RELATED ROUTINES</h3>
<p><b>GenerateMessageID</b> uses the current time, <b>nnrpd</b>'s process ID, a global static counter incrementing at each post in the same NNTP session, and a fully qualified domain name, which is passed as an argument, to create a Message-ID header field that is highly likely to be unique. The returned value points to static space that is reused on subsequent calls. If the argument is NULL, <b>inn_getfqdn</b> is called to find a suitable FQDN (using <i>domain</i> as set in <i>inn.conf</i> to qualify the local host name if local host cannot be resolved in DNS).</p>
<p><b>HeaderCleanFrom</b> removes the extraneous information from the value of a From or Reply-To header field and leaves just the official mailing address. In particular, the following transformations are made to the <i>from</i> parameter:</p>
<ul> <li>address --&gt; address</li> <li>address (stuff) --&gt; address</li> <li>stuff &lt;address&gt; --&gt; address</li>
</ul>
<p>The transformations are simple, based on RFC 5536 which limits the format of the header field.</p>
<p><b>DDstart</b>, <b>DDcheck</b>, and <b>DDend</b> are used to set the Distribution header field; the &quot;DD&quot; stands for <i>Default Distribution</i>. The <i>distrib.pats</i> file is consulted to determine the proper value for the Distribution header field after all newsgroups have been checked. <b>DDstart</b> begins the parsing. It returns a pointer to an opaque handle that should be used on subsequent calls. The <i>FromServer</i> and <i>ToServer</i> parameters should be &quot;FILE&quot;'s connected to the NNTP server for input and output, respectively. If either parameter is NULL, then an empty default will ultimately be returned if the file is not locally available.</p>
<p><b>DDcheck</b> should be called with the handle, <i>h</i>, returned by <b>DDstart</b> and a newsgroup, <i>group</i>, to check. It can be called as often as necessary.</p>
<p><b>DDend</b> releases any state maintained in the handle and returns an allocated copy of the text that should be used for the Distribution header field.</p> <h3>CANCEL-LOCK</h3>
<p>These routines are available in <i>libinn</i> if INN was built with Cancel-Lock support (otherwise they are stub functions which are always returning false). The &quot;configure&quot; script automatically enables that support if it finds libcanlock.</p>
<p><b>gen_cancel_lock</b> expects a Message-ID, a username (possibly NULL) and the address of a pointer where it will write elements suitable for the body of a Cancel-Lock header field.</p>
<p><b>gen_cancel_key</b> expects a Control header field body (possibly NULL), a Supersedes header field body (possibly NULL), a username (possibly NULL) and the address of a pointer where it will write elements suitable for the body of a Cancel-Key header field. This function extracts the Message-ID from the Control header field body or, if NULL, from the Supersedes header field body. If the header field used for that extraction is not correctly formatted, or they are both NULL, or no Message-ID is found, it will result in a failure.</p>
<p>These functions return true if all the elements were written, false on failure. The <i>canbuff</i> string will be allocated by these functions, unless they return false. The caller is responsible for freeing it.</p>
<p>For each admin secret in the <i>canlockadmin</i> vector set in <i>inn.conf</i>, and for each user secret set in the <i>canlockuser</i> vector set in <i>inn.conf</i> if <i>username</i> is not NULL, <b>gen_cancel_lock</b> will generate in <i>canbuff</i> both sha1 and sha256 Base64-encoded hashes. Regarding <b>gen_cancel_key</b>, it will be for each admin secret in the <i>canlockadmin</i> vector if <i>username</i> is NULL or for each user secret in the <i>canlockuser</i> vector if <i>username</i> is not NULL.</p>
<p><b>verify_cancel_lock</b> expects pointers to Cancel-Key and Cancel-Lock header field bodies. This function verifies that <i>c_key_header</i> contains an element matching one of those present in <i>c_lock_header</i>. It returns true if at least one element matches. Otherwise, false is returned, that is to say the cancel or supersede request cannot be authenticated.</p> <h3>CLIENT ACTIVE FILE</h3>
<p><b>CAopen</b> and <b>CAclose</b> provide news clients with access to the <i>active</i> file; the &quot;CA&quot; stands for <i>Client Active</i>. <b>CAopen</b> opens the <i>active</i> file for reading. It returns a pointer to an open &quot;FILE&quot;, or NULL on error. If a local or NFS-mounted copy exists, <b>CAopen</b> will use that file. The <i>FromServer</i> and <i>ToServer</i> parameters should be &quot;FILE&quot;'s connected to the NNTP server for input and output, respectively. See <b>NNTPremoteopen</b> or <b>NNTPlocalopen</b>, below. If either parameter is NULL, then <b>CAopen</b> will just return NULL if the file is not locally available. If they are not NULL, <b>CAopen</b> will use them to query the NNTP server using the LIST command to make a local temporary copy.</p>
<p>The <b>CAlistopen</b> sends a LIST command to the server and returns a temporary file containing the results. The <i>request</i> parameter, if not NULL, will be sent as an argument to the command. Unlike <b>CAopen</b>, this routine will never use a locally-available copy of the <i>active</i> file.</p>
<p><b>CAclose</b> closes the <i>active</i> file and removes any temporary file that might have been created by <b>CAopen</b> or <b>CAlistopen</b>.</p> <h3>FILE LOCKING</h3>
<p><b>inn_lock_file</b> tries to lock the file descriptor <i>fd</i>. If <i>block</i> is true, it will block until the lock can be made, otherwise it will return false if the file cannot be locked. <i>type</i> is one of &quot;INN_LOCK_READ&quot;, &quot;INN_LOCK_WRITE&quot; or &quot;INN_LOCK_UNLOCK&quot;. It returns false on failure or true on success.</p> <h3>NNTP FUNCTIONS</h3>
<p><b>NNTPlocalopen</b> opens a connection to the private port of an InterNetNews server running on the local host, if &quot;HAVE_UNIX_DOMAIN_SOCKETS&quot; in <i>include/config.h</i> is defined. It returns &quot;-1&quot; on failure, or &quot;0&quot; on success. <i>FromServerp</i> and <i>ToServerp</i> will be filled in with &quot;FILE&quot;'s which can be used to communicate with the server. <i>errbuff</i> can either be NULL or a pointer to a buffer at least 512 bytes long. If not NULL, and the server refuses the connection, then it will be filled in with the text of the server's reply. <i>len</i> should be the length of the <i>errbuff</i> buffer. This routine is not for general use. If &quot;HAVE_UNIX_DOMAIN_SOCKETS&quot; in <i>include/config.h</i> is not defined, this is a stub routine, for compatibility with systems that have Unix-domain stream sockets, and it then always returns &quot;-1&quot;.</p>
<p><b>NNTPremoteopen</b> does the same, except that it uses the <i>server</i> parameter set in <i>inn.conf</i> as the local server, and opens a connection to the <i>port</i>. Any client program can use this routine. It returns &quot;-1&quot; on failure, or &quot;0&quot; on success.</p>
<p><b>NNTPconnect</b> is the same as <b>NNTPremoteopen</b> except that the desired host is given as the <i>host</i> parameter.</p>
<p><b>NNTPsendarticle</b> writes <i>text</i> on <i>ToServer</i> using NNTP conventions for line termination. The text should consist of one or more lines ending with a newline. If <i>terminate</i> is true, then the routine will also write the NNTP data-termination marker on the stream. It returns &quot;-1&quot; on failure, or &quot;0&quot; on success.</p>
<p><b>NNTPsendpassword</b> sends authentication information to an NNTP server by finding the appropriate entry in the <i>passwd.nntp</i> file. <i>server</i> contains the name of the host; the <i>server</i> parameter in <i>inn.conf</i> will be used if <i>server</i> is NULL. <i>FromServer</i> and <i>ToServer</i> should be &quot;FILE&quot;'s that are connected to the server. No action is taken if the specified host is not listed in the password file.</p> <h3>HASHES</h3>
<p><b>HashMessageID</b> returns hashed Message-ID using MD5.</p> <h3>OTHER USEFUL FUNCTIONS</h3>
<p><b>inn_getfqdn</b> returns the fully qualified domain name of the local host. <b>inn_getfqdn</b> first tries to retrieve it from the INN_HOSTNAME environment variable if set, then from <a href="/docs/linux/man/3-gethostname/">gethostname</a>(3) and <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) calls. The check is very simple; if the retrieved hostname contains a period, then it is assumed to have the full domain name. Otherwise, if <i>domain</i> is set in <i>inn.conf</i>, a dot followed with the value of <i>domain</i> is appended to the retrieved hostname to qualify the local host name. The returned value points to newly-allocated memory that the caller is responsible for freeing, or NULL on error.</p>
<p><b>GetModeratorAddress</b> returns the mailing address of the moderator for specified <i>group</i> or NULL on error. <i>moderatormailer</i> is used as its address, if there is no matched moderator. See <a href="/docs/linux/man/5-moderators/">moderators</a>(5) for details on how the address is determined. <b>GetModeratorAddress</b> does no checking to see if the specified group is actually moderated. The returned value points to static space that is reused on subsequent calls. The <i>FromServer</i> and <i>ToServer</i> parameters should be &quot;FILE&quot;'s connected to the NNTP server for input and output, respectively. If either of these parameters is NULL, then an attempt to get the list from a local copy is made.</p> <h3>MISCELLANEOUS</h3>
<p><b>GetResourceUsage</b> fills in the <i>usertime</i> and <i>systime</i> parameters with the total user and system time used by the current process and any children it may have spawned. If &quot;HAVE_GETRUSAGE&quot; in <i>include/config.h</i> is defined, it gets the values by doing a <a href="/docs/linux/man/2-getrusage/">getrusage</a>(2) system call; otherwise it calls <a href="/docs/linux/man/2-times/">times</a>(2). It returns &quot;-1&quot; on failure, or &quot;0&quot; on success.</p>
<p><b>Radix32</b> converts the number in <i>value</i> into a radix-32 string into the buffer pointed to by <i>buff</i>. The number is split into five-bit pieces and each piece is converted into a character using the alphabet &quot;0..9a..v&quot; to represent the numbers &quot;0..32&quot;. Only the lowest 32 bits of <i>value</i> are used, so <i>buff</i> needs only pointing to a buffer of eight bytes (seven characters and the trailing &quot;\0&quot;).</p>
<p><b>ReadInFile</b> reads the file named <i>name</i> into allocated memory, appending a terminating &quot;\0&quot; byte. It returns a pointer to the space, or NULL on error. If <i>Sbp</i> is not NULL, it is taken as the address of a place to store the results of a <a href="/docs/linux/man/2-stat/">stat</a>(2) call.</p>
<p><b>ReadInDescriptor</b> performs the same function as <b>ReadInFile</b> except that <i>fd</i> refers to an already-open file.</p> <h3>FILE DESCRIPTOR RESERVATION</h3>
<p><b>fdreserve</b> permits reserving <i>fdnum</i> file descriptors for future use. On platforms that have a stdio limitation, such as 64-bit Solaris versions prior to 11.0, all 32-bit Solaris versions and 32-bit applications running on 64-bit Solaris, low-numbered file descriptors can then be kept and re-used for stdio. Without this mechanism, some essential files like the <i>history</i> file may not have any file descriptor left when being reopened after a closure for some operations, and stdio would fail.</p>
<p>These file descriptors all read &quot;/dev/null&quot;, until <b>Fopen</b> is called on them. If <i>fdnum</i> is &quot;0&quot; or negative, all reserved file descriptors are closed. Otherwise, <i>fdnum</i> file descriptors are reserved. If this function is called again with a higher <i>fdnum</i> value, it reserves more file descriptors; with a lower <i>fdnum</i> value, it closes the supernumerary reserved file descriptors. It returns true when all the file descriptors have been successfully reserved, and false otherwise, in which case all the reserved file descriptors are closed, even if some of them were previously in use.</p>
<p><b>Fopen</b> opens the file <i>name</i> in the given <i>mode</i>, using the file descriptor in position <i>fdindex</i> in the reserved file descriptors. If <i>fdindex</i> is lower than the number of reserved file descriptors, <b>Fopen</b> uses the corresponding one. Otherwise, it just calls fopen(2) without re-using a reserved file descriptor. It returns a pointer to a FILE struct, or NULL on failure.</p>
<p><b>Fclose</b> closes the file descriptor used for <i>fp</i> without keeping it, unless this file descriptor was a reserved one, in which case it is kept (and read &quot;/dev/null&quot;). It returns &quot;0&quot; on success. Any other value (like EOF) is a failure.</p> <h3>FILE DESCRIPTOR LIMITS</h3>
<p><b>getfdlimit</b> returns the limit on open file descriptors. It uses the <a href="/docs/linux/man/2-getrlimit/">getrlimit</a>(2) function when available. If not, it tries sysconf(2), then <a href="/docs/linux/man/2-getdtablesize/">getdtablesize</a>(2), then ulimit(2), then a possible hard-coded &quot;NOFILE&quot; constant in the <i>sys/param.h</i> system header, or then falls back to the POSIX-guaranteed minimum of 20.</p>
<p><b>setfdlimit</b> sets the limit on open file descriptors to the given parameter <i>limit</i>. It uses the <a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2) function when available. It returns &quot;1&quot; on success, and &quot;-1&quot; on failure (when <a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2) is not available or <i>limit</i> is higher than <a href="/docs/linux/man/2-select/">select</a>(2) can handle, checking against &quot;FD_SETSIZE&quot;).</p>
<p><b>isvalidfd</b> returns true if <i>fd</i> is not higher than the system supports, and false otherwise.</p> <h3>FILE DESCRIPTOR FLAGS</h3>
<p><b>fdflag_close_exec</b> can make a descriptor <i>close-on-exec</i> so that it is not shared with any child processes. If the flag is true, the file is so marked; if false, the <i>close-on-exec</i> mode is cleared. It returns false on failure (or when the function is unsupported) or true on success.</p>
<p><b>fdflag_nonblocking</b> enables (if <i>flag</i> is true) or disables (if <i>flag</i> is false) non-blocking I/O on the indicated &quot;socket_type&quot; (which can be a non-socket file descriptor on UNIX systems, but a &quot;socket_type&quot; is expected on Windows). It returns false on failure or true on success.</p> <h2>EXAMPLES</h2>
<pre>    #include &quot;inn/fdflag.h&quot;
    #include &quot;inn/libinn.h&quot;
    char *p;
    char frombuff[256], errbuff[256];
    FILE *F;
    FILE *ToServer;
    FILE *FromServer;
    int port = 119;
    strlcpy(frombuff, HDR(HDR__FROM), sizeof(frombuff));
    HeaderCleanFrom(frombuff);
    if ((F = CAopen(FromServer, ToServer)) == NULL)
        Fatal(&quot;Can't open active file&quot;);
    /* Don't pass the file on to our children. */
    fdflag_close_exec(fileno(F), true);
    /* Make a local copy. */
    p = ReadInDescriptor(fileno(F), (struct stat *) NULL);
    /* Close the file. */
    CAclose();
    if (NNTPremoteopen(port, &amp;FromServer, &amp;ToServer, errbuff,
                       sizeof(errbuff)) &lt; 0)
        Fatal(&quot;Can't connect to server&quot;);
    if ((p = GetModeratorAddress(NULL, NULL, &quot;comp.sources.unix&quot;,
                                 &quot;%s@example.com&quot;)) == NULL)
        Fatal(&quot;Can't find moderator's address&quot;);
</pre> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten into POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-active/">active</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), libinn_clientlib(3), libinn_dbz(3), libinn_inndcomm(3), libinn_list(3), libinn_qio(3), libinn_tst(3), libinn_uwildmat(3), <a href="/docs/linux/man/5-moderators/">moderators</a>(5), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5).</p>

---

title: "libcurl-errors(3)"
name: "libcurl-errors"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcurl-errors/"
description: "libcurl-errors – error codes in libcurl"
---

<p>libcurl-errors – error codes in libcurl</p> <h2>DESCRIPTION</h2>
<p>This man page includes most, if not all, available error codes in libcurl. Why they occur and possibly what you can do to fix the problem are also included.</p> <h2>CURLcode</h2>
<p>Almost all &quot;easy&quot; interface functions return a CURLcode error code. No matter what, using the <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> option <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> is a good idea as it gives you a human readable error string that may offer more details about the cause of the error than the error code alone. <i><a href="/docs/linux/man/3-curl_easy_strerror/">curl_easy_strerror</a>(3)</i> can be called to get an error string from a given CURLcode number.</p>
<p>CURLcode is one of the following:</p>
<dl> 
<dt>CURLE_OK (0)</dt> 
<dd>All fine. Proceed as usual.</dd> 
<dt>CURLE_UNSUPPORTED_PROTOCOL (1)</dt> 
<dd>The URL you passed to libcurl used a protocol that this libcurl does not support. The support might be a compile-time option that you did not use, it can be a misspelled protocol string or a protocol libcurl has no code for.</dd> 
<dt>CURLE_FAILED_INIT (2)</dt> 
<dd>Early initialization code failed. This is likely to be an internal error or problem, or a resource problem where something fundamental could not get done at init time.</dd> 
<dt>CURLE_URL_MALFORMAT (3)</dt> 
<dd>The URL was not properly formatted.</dd> 
<dt>CURLE_NOT_BUILT_IN (4)</dt> 
<dd>A requested feature, protocol or option was not found built into this libcurl due to a build-time decision. This means that a feature or option was not enabled or explicitly disabled when libcurl was built and in order to get it to function you have to get a rebuilt libcurl.</dd> 
<dt>CURLE_COULDNT_RESOLVE_PROXY (5)</dt> 
<dd>Could not resolve proxy. The given proxy host could not be resolved.</dd> 
<dt>CURLE_COULDNT_RESOLVE_HOST (6)</dt> 
<dd>Could not resolve host. The given remote host was not resolved.</dd> 
<dt>CURLE_COULDNT_CONNECT (7)</dt> 
<dd>Failed to connect() to host or proxy.</dd> 
<dt>CURLE_WEIRD_SERVER_REPLY (8)</dt> 
<dd>The server sent data libcurl could not parse. This error code was known as <i>CURLE_FTP_WEIRD_SERVER_REPLY</i> before 7.51.0.</dd> 
<dt>CURLE_REMOTE_ACCESS_DENIED (9)</dt> 
<dd>We were denied access to the resource given in the URL. For FTP, this occurs while trying to change to the remote directory.</dd> 
<dt>CURLE_FTP_ACCEPT_FAILED (10)</dt> 
<dd>While waiting for the server to connect back when an active FTP session is used, an error code was sent over the control connection or similar.</dd> 
<dt>CURLE_FTP_WEIRD_PASS_REPLY (11)</dt> 
<dd>After having sent the FTP password to the server, libcurl expects a proper reply. This error code indicates that an unexpected code was returned.</dd> 
<dt>CURLE_FTP_ACCEPT_TIMEOUT (12)</dt> 
<dd>During an active FTP session while waiting for the server to connect, the <i><a href="/docs/linux/man/3-curlopt_accepttimeout_ms/">CURLOPT_ACCEPTTIMEOUT_MS</a>(3)</i> (or the internal default) timeout expired.</dd> 
<dt>CURLE_FTP_WEIRD_PASV_REPLY (13)</dt> 
<dd>libcurl failed to get a sensible result back from the server as a response to either a PASV or an EPSV command. The server is flawed.</dd> 
<dt>CURLE_FTP_WEIRD_227_FORMAT (14)</dt> 
<dd>FTP servers return a 227-line as a response to a PASV command. If libcurl fails to parse that line, this return code is passed back.</dd> 
<dt>CURLE_FTP_CANT_GET_HOST (15)</dt> 
<dd>An internal failure to lookup the host used for the new connection.</dd> 
<dt>CURLE_HTTP2 (16)</dt> 
<dd>A problem was detected in the HTTP2 framing layer. This is somewhat generic and can be one out of several problems, see the error buffer for details.</dd> 
<dt>CURLE_FTP_COULDNT_SET_TYPE (17)</dt> 
<dd>Received an error when trying to set the transfer mode to binary or ASCII.</dd> 
<dt>CURLE_PARTIAL_FILE (18)</dt> 
<dd>A file transfer was shorter or larger than expected. This happens when the server first reports an expected transfer size, and then delivers data that does not match the previously given size.</dd> 
<dt>CURLE_FTP_COULDNT_RETR_FILE (19)</dt> 
<dd>This was either a weird reply to a 'RETR' command or a zero byte transfer complete.</dd> 
<dt>Obsolete error (20)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_QUOTE_ERROR (21)</dt> 
<dd>When sending custom &quot;QUOTE&quot; commands to the remote server, one of the commands returned an error code that was 400 or higher (for FTP) or otherwise indicated unsuccessful completion of the command.</dd> 
<dt>CURLE_HTTP_RETURNED_ERROR (22)</dt> 
<dd>This is returned if <i><a href="/docs/linux/man/3-curlopt_failonerror/">CURLOPT_FAILONERROR</a>(3)</i> is set TRUE and the HTTP server returns an error code that is &gt;= 400.</dd> 
<dt>CURLE_WRITE_ERROR (23)</dt> 
<dd>An error occurred when writing received data to a local file, or an error was returned to libcurl from a write callback.</dd> 
<dt>Obsolete error (24)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_UPLOAD_FAILED (25)</dt> 
<dd>Failed starting the upload. For FTP, the server typically denied the STOR command. The error buffer usually contains the server's explanation for this.</dd> 
<dt>CURLE_READ_ERROR (26)</dt> 
<dd>There was a problem reading a local file or an error returned by the read callback.</dd> 
<dt>CURLE_OUT_OF_MEMORY (27)</dt> 
<dd>A memory allocation request failed. This is serious badness and things are severely screwed up if this ever occurs.</dd> 
<dt>CURLE_OPERATION_TIMEDOUT (28)</dt> 
<dd>Operation timeout. The specified time-out period was reached according to the conditions.</dd> 
<dt>Obsolete error (29)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_FTP_PORT_FAILED (30)</dt> 
<dd>The FTP PORT command returned error. This mostly happens when you have not specified a good enough address for libcurl to use. See <i><a href="/docs/linux/man/3-curlopt_ftpport/">CURLOPT_FTPPORT</a>(3)</i>.</dd> 
<dt>CURLE_FTP_COULDNT_USE_REST (31)</dt> 
<dd>The FTP REST command returned error. This should never happen if the server is sane.</dd> 
<dt>Obsolete error (32)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_RANGE_ERROR (33)</dt> 
<dd>The server does not support or accept range requests.</dd> 
<dt>Obsolete error (34)</dt> 
<dd>Not used since 7.56.0.</dd> 
<dt>CURLE_SSL_CONNECT_ERROR (35)</dt> 
<dd>A problem occurred somewhere in the SSL/TLS handshake. You really want the error buffer and read the message there as it pinpoints the problem slightly more. Could be certificates (file formats, paths, permissions), passwords, and others.</dd> 
<dt>CURLE_BAD_DOWNLOAD_RESUME (36)</dt> 
<dd>The download could not be resumed because the specified offset was out of the file boundary.</dd> 
<dt>CURLE_FILE_COULDNT_READ_FILE (37)</dt> 
<dd>A file given with FILE:// could not be opened. Most likely because the file path does not identify an existing file. Did you check file permissions?</dd> 
<dt>CURLE_LDAP_CANNOT_BIND (38)</dt> 
<dd>LDAP cannot bind. LDAP bind operation failed.</dd> 
<dt>CURLE_LDAP_SEARCH_FAILED (39)</dt> 
<dd>LDAP search failed.</dd> 
<dt>Obsolete error (40)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>Obsolete error (41)</dt> 
<dd>Not used since 7.53.0.</dd> 
<dt>CURLE_ABORTED_BY_CALLBACK (42)</dt> 
<dd>Aborted by callback. A callback returned &quot;abort&quot; to libcurl.</dd> 
<dt>CURLE_BAD_FUNCTION_ARGUMENT (43)</dt> 
<dd>A function was called with a bad parameter.</dd> 
<dt>Obsolete error (44)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_INTERFACE_FAILED (45)</dt> 
<dd>Interface error. A specified outgoing interface could not be used. Set which interface to use for outgoing connections' source IP address with <i><a href="/docs/linux/man/3-curlopt_interface/">CURLOPT_INTERFACE</a>(3)</i>.</dd> 
<dt>Obsolete error (46)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_TOO_MANY_REDIRECTS (47)</dt> 
<dd>Too many redirects. When following redirects, libcurl hit the maximum amount. Set your limit with <i><a href="/docs/linux/man/3-curlopt_maxredirs/">CURLOPT_MAXREDIRS</a>(3)</i>.</dd> 
<dt>CURLE_UNKNOWN_OPTION (48)</dt> 
<dd>An option passed to libcurl is not recognized/known. Refer to the appropriate documentation. This is most likely a problem in the program that uses libcurl. The error buffer might contain more specific information about which exact option it concerns.</dd> 
<dt>CURLE_SETOPT_OPTION_SYNTAX (49)</dt> 
<dd>An option passed in to a setopt was wrongly formatted. See error message for details about what option.</dd> 
<dt>Obsolete errors (50-51)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_GOT_NOTHING (52)</dt> 
<dd>Nothing was returned from the server, and under the circumstances, getting nothing is considered an error.</dd> 
<dt>CURLE_SSL_ENGINE_NOTFOUND (53)</dt> 
<dd>The specified crypto engine was not found.</dd> 
<dt>CURLE_SSL_ENGINE_SETFAILED (54)</dt> 
<dd>Failed setting the selected SSL crypto engine as default.</dd> 
<dt>CURLE_SEND_ERROR (55)</dt> 
<dd>Failed sending network data.</dd> 
<dt>CURLE_RECV_ERROR (56)</dt> 
<dd>Failure with receiving network data.</dd> 
<dt>Obsolete error (57)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_SSL_CERTPROBLEM (58)</dt> 
<dd>problem with the local client certificate.</dd> 
<dt>CURLE_SSL_CIPHER (59)</dt> 
<dd>Could not use specified cipher.</dd> 
<dt>CURLE_PEER_FAILED_VERIFICATION (60)</dt> 
<dd>The remote server's SSL certificate or SSH fingerprint was deemed not OK. This error code has been unified with CURLE_SSL_CACERT since 7.62.0. Its previous value was 51.</dd> 
<dt>CURLE_BAD_CONTENT_ENCODING (61)</dt> 
<dd>Unrecognized transfer encoding.</dd> 
<dt>Obsolete error (62)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_FILESIZE_EXCEEDED (63)</dt> 
<dd>Maximum file size exceeded.</dd> 
<dt>CURLE_USE_SSL_FAILED (64)</dt> 
<dd>Requested FTP SSL level failed.</dd> 
<dt>CURLE_SEND_FAIL_REWIND (65)</dt> 
<dd>When doing a send operation curl had to rewind the data to retransmit, but the rewinding operation failed.</dd> 
<dt>CURLE_SSL_ENGINE_INITFAILED (66)</dt> 
<dd>Initiating the SSL Engine failed.</dd> 
<dt>CURLE_LOGIN_DENIED (67)</dt> 
<dd>The remote server denied curl to login</dd> 
<dt>CURLE_TFTP_NOTFOUND (68)</dt> 
<dd>File not found on TFTP server.</dd> 
<dt>CURLE_TFTP_PERM (69)</dt> 
<dd>Permission problem on TFTP server.</dd> 
<dt>CURLE_REMOTE_DISK_FULL (70)</dt> 
<dd>Out of disk space on the server.</dd> 
<dt>CURLE_TFTP_ILLEGAL (71)</dt> 
<dd>Illegal TFTP operation.</dd> 
<dt>CURLE_TFTP_UNKNOWNID (72)</dt> 
<dd>Unknown TFTP transfer ID.</dd> 
<dt>CURLE_REMOTE_FILE_EXISTS (73)</dt> 
<dd>File already exists and is not overwritten.</dd> 
<dt>CURLE_TFTP_NOSUCHUSER (74)</dt> 
<dd>This error should never be returned by a properly functioning TFTP server.</dd> 
<dt>Obsolete error (75-76)</dt> 
<dd>Not used in modern versions.</dd> 
<dt>CURLE_SSL_CACERT_BADFILE (77)</dt> 
<dd>Problem with reading the SSL CA cert (path? access rights?)</dd> 
<dt>CURLE_REMOTE_FILE_NOT_FOUND (78)</dt> 
<dd>The resource referenced in the URL does not exist.</dd> 
<dt>CURLE_SSH (79)</dt> 
<dd>An unspecified error occurred during the SSH session.</dd> 
<dt>CURLE_SSL_SHUTDOWN_FAILED (80)</dt> 
<dd>Failed to shut down the SSL connection.</dd> 
<dt>CURLE_AGAIN (81)</dt> 
<dd>Socket is not ready for send/recv. Wait until it is ready and try again. This return code is only returned from <i><a href="/docs/linux/man/3-curl_easy_recv/">curl_easy_recv</a>(3)</i> and <i><a href="/docs/linux/man/3-curl_easy_send/">curl_easy_send</a>(3)</i></dd> 
<dt>CURLE_SSL_CRL_BADFILE (82)</dt> 
<dd>Failed to load CRL file</dd> 
<dt>CURLE_SSL_ISSUER_ERROR (83)</dt> 
<dd>Issuer check failed</dd> 
<dt>CURLE_FTP_PRET_FAILED (84)</dt> 
<dd>The FTP server does not understand the PRET command at all or does not support the given argument. Be careful when using <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i>, a custom LIST command is sent with the PRET command before PASV as well.</dd> 
<dt>CURLE_RTSP_CSEQ_ERROR (85)</dt> 
<dd>Mismatch of RTSP CSeq numbers.</dd> 
<dt>CURLE_RTSP_SESSION_ERROR (86)</dt> 
<dd>Mismatch of RTSP Session Identifiers.</dd> 
<dt>CURLE_FTP_BAD_FILE_LIST (87)</dt> 
<dd>Unable to parse FTP file list (during FTP wildcard downloading).</dd> 
<dt>CURLE_CHUNK_FAILED (88)</dt> 
<dd>Chunk callback reported error.</dd> 
<dt>CURLE_NO_CONNECTION_AVAILABLE (89)</dt> 
<dd>(For internal use only, is never returned by libcurl) No connection available, the session is queued.</dd> 
<dt>CURLE_SSL_PINNEDPUBKEYNOTMATCH (90)</dt> 
<dd>Failed to match the pinned key specified with <i><a href="/docs/linux/man/3-curlopt_pinnedpublickey/">CURLOPT_PINNEDPUBLICKEY</a>(3)</i>.</dd> 
<dt>CURLE_SSL_INVALIDCERTSTATUS (91)</dt> 
<dd>Status returned failure when asked with <i>CURLOPT_SSL_VERIFYSTATUS(3)</i>.</dd> 
<dt>CURLE_HTTP2_STREAM (92)</dt> 
<dd>Stream error in the HTTP/2 framing layer.</dd> 
<dt>CURLE_RECURSIVE_API_CALL (93)</dt> 
<dd>An API function was called from inside a callback.</dd> 
<dt>CURLE_AUTH_ERROR (94)</dt> 
<dd>An authentication function returned an error.</dd> 
<dt>CURLE_HTTP3 (95)</dt> 
<dd>A problem was detected in the HTTP/3 layer. This is somewhat generic and can be one out of several problems, see the error buffer for details.</dd> 
<dt>CURLE_QUIC_CONNECT_ERROR (96)</dt> 
<dd>QUIC connection error. This error may be caused by an SSL library error. QUIC is the protocol used for HTTP/3 transfers.</dd> 
<dt>CURLE_PROXY (97)</dt> 
<dd>Proxy handshake error. <i>CURLINFO_PROXY_ERROR(3)</i> provides extra details on the specific problem.</dd> 
<dt>CURLE_SSL_CLIENTCERT (98)</dt> 
<dd>SSL Client Certificate required.</dd> 
<dt>CURLE_UNRECOVERABLE_POLL (99)</dt> 
<dd>An internal call to poll() or select() returned error that is not recoverable.</dd> 
<dt>CURLE_TOO_LARGE (100)</dt> 
<dd>A value or data field grew larger than allowed.</dd> 
<dt>CURLE_ECH_REQUIRED (101)</dt> 
<dd>ECH was attempted but failed.</dd>
</dl> <h2>CURLMcode</h2>
<p>This is the generic return code used by functions in the libcurl multi interface. Also consider <i><a href="/docs/linux/man/3-curl_multi_strerror/">curl_multi_strerror</a>(3)</i>.</p>
<dl> 
<dt>CURLM_CALL_MULTI_PERFORM (-1)</dt> 
<dd>This is not really an error. It means you should call <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> again without doing select() or similar in between. Before version 7.20.0 (released on February 9 2010) this could be returned by <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i>, but in later versions this return code is never used.</dd> 
<dt>CURLM_CALL_MULTI_SOCKET (-1)</dt> 
<dd>An alias for <i>CURLM_CALL_MULTI_PERFORM</i>. Never returned by modern libcurl versions.</dd> 
<dt>CURLM_OK (0)</dt> 
<dd>Things are fine.</dd> 
<dt>CURLM_BAD_HANDLE (1)</dt> 
<dd>The passed-in handle is not a valid <i>CURLM</i> handle.</dd> 
<dt>CURLM_BAD_EASY_HANDLE (2)</dt> 
<dd>An easy handle was not good/valid. It could mean that it is not an easy handle at all, or possibly that the handle already is in use by this or another multi handle.</dd> 
<dt>CURLM_OUT_OF_MEMORY (3)</dt> 
<dd>You are doomed.</dd> 
<dt>CURLM_INTERNAL_ERROR (4)</dt> 
<dd>This can only be returned if libcurl bugs. Please report it to us.</dd> 
<dt>CURLM_BAD_SOCKET (5)</dt> 
<dd>The passed-in socket is not a valid one that libcurl already knows about.</dd> 
<dt>CURLM_UNKNOWN_OPTION (6)</dt> 
<dd>curl_multi_setopt() with unsupported option</dd> 
<dt>CURLM_ADDED_ALREADY (7)</dt> 
<dd>An easy handle already added to a multi handle was attempted to get added a second time.</dd> 
<dt>CURLM_RECURSIVE_API_CALL (8)</dt> 
<dd>An API function was called from inside a callback.</dd> 
<dt>CURLM_WAKEUP_FAILURE (9)</dt> 
<dd>Wake up is unavailable or failed.</dd> 
<dt>CURLM_BAD_FUNCTION_ARGUMENT (10)</dt> 
<dd>A function was called with a bad parameter.</dd> 
<dt>CURLM_ABORTED_BY_CALLBACK (11)</dt> 
<dd>A multi handle callback returned error.</dd> 
<dt>CURLM_UNRECOVERABLE_POLL (12)</dt> 
<dd>An internal call to poll() or select() returned error that is not recoverable.</dd>
</dl> <h2>CURLSHcode</h2>
<p>The &quot;share&quot; interface returns a <b>CURLSHcode</b> to indicate when an error has occurred. Also consider <i><a href="/docs/linux/man/3-curl_share_strerror/">curl_share_strerror</a>(3)</i>.</p>
<dl> 
<dt>CURLSHE_OK (0)</dt> 
<dd>All fine. Proceed as usual.</dd> 
<dt>CURLSHE_BAD_OPTION (1)</dt> 
<dd>An invalid option was passed to the function.</dd> 
<dt>CURLSHE_IN_USE (2)</dt> 
<dd>The share object is currently in use.</dd> 
<dt>CURLSHE_INVALID (3)</dt> 
<dd>An invalid share object was passed to the function.</dd> 
<dt>CURLSHE_NOMEM (4)</dt> 
<dd>Not enough memory was available.</dd> 
<dt>CURLSHE_NOT_BUILT_IN (5)</dt> 
<dd>The requested sharing could not be done because the library you use do not have that particular feature enabled.</dd>
</dl> <h2>CURLUcode</h2>
<p>The URL interface returns a <i>CURLUcode</i> to indicate when an error has occurred. Also consider <i>curl_url_strerror(3)</i>.</p>
<dl> 
<dt>CURLUE_OK (0)</dt> 
<dd>All fine. Proceed as usual.</dd> 
<dt>CURLUE_BAD_HANDLE (1)</dt> 
<dd>An invalid URL handle was passed as argument.</dd> 
<dt>CURLUE_BAD_PARTPOINTER (2)</dt> 
<dd>An invalid 'part' argument was passed as argument.</dd> 
<dt>CURLUE_MALFORMED_INPUT (3)</dt> 
<dd>A malformed input was passed to a URL API function.</dd> 
<dt>CURLUE_BAD_PORT_NUMBER (4)</dt> 
<dd>The port number was not a decimal number between 0 and 65535.</dd> 
<dt>CURLUE_UNSUPPORTED_SCHEME (5)</dt> 
<dd>This libcurl build does not support the given URL scheme.</dd> 
<dt>CURLUE_URLDECODE (6)</dt> 
<dd>URL decode error, most likely because of rubbish in the input.</dd> 
<dt>CURLUE_OUT_OF_MEMORY (7)</dt> 
<dd>A memory function failed.</dd> 
<dt>CURLUE_USER_NOT_ALLOWED (8)</dt> 
<dd>Credentials was passed in the URL when prohibited.</dd> 
<dt>CURLUE_UNKNOWN_PART (9)</dt> 
<dd>An unknown part ID was passed to a URL API function.</dd> 
<dt>CURLUE_NO_SCHEME (10)</dt> 
<dd>There is no scheme part in the URL.</dd> 
<dt>CURLUE_NO_USER (11)</dt> 
<dd>There is no user part in the URL.</dd> 
<dt>CURLUE_NO_PASSWORD (12)</dt> 
<dd>There is no password part in the URL.</dd> 
<dt>CURLUE_NO_OPTIONS (13)</dt> 
<dd>There is no options part in the URL.</dd> 
<dt>CURLUE_NO_HOST (14)</dt> 
<dd>There is no host part in the URL.</dd> 
<dt>CURLUE_NO_PORT (15)</dt> 
<dd>There is no port part in the URL.</dd> 
<dt>CURLUE_NO_QUERY (16)</dt> 
<dd>There is no query part in the URL.</dd> 
<dt>CURLUE_NO_FRAGMENT (17)</dt> 
<dd>There is no fragment part in the URL.</dd> 
<dt>CURLUE_NO_ZONEID (18)</dt> 
<dd>There is no zone id set in the URL.</dd> 
<dt>CURLUE_BAD_FILE_URL (19)</dt> 
<dd>The file:// URL is invalid.</dd> 
<dt>CURLUE_BAD_FRAGMENT (20)</dt> 
<dd>The fragment part of the URL contained bad or invalid characters.</dd> 
<dt>CURLUE_BAD_HOSTNAME (21)</dt> 
<dd>The hostname contained bad or invalid characters.</dd> 
<dt>CURLUE_BAD_IPV6 (22)</dt> 
<dd>The IPv6 address hostname contained bad or invalid characters.</dd> 
<dt>CURLUE_BAD_LOGIN (23)</dt> 
<dd>The login part of the URL contained bad or invalid characters.</dd> 
<dt>CURLUE_BAD_PASSWORD (24)</dt> 
<dd>The password part of the URL contained bad or invalid characters.</dd> 
<dt>CURLUE_BAD_PATH (25)</dt> 
<dd>The path part of the URL contained bad or invalid characters.</dd> 
<dt>CURLUE_BAD_QUERY (26)</dt> 
<dd>The query part of the URL contained bad or invalid characters.</dd> 
<dt>CURLUE_BAD_SCHEME (27)</dt> 
<dd>The scheme part of the URL contained bad or invalid characters.</dd> 
<dt>CURLUE_BAD_SLASHES (28)</dt> 
<dd>The URL contained an invalid number of slashes.</dd> 
<dt>CURLUE_BAD_USER (29)</dt> 
<dd>The user part of the URL contained bad or invalid characters.</dd> 
<dt>CURLUE_LACKS_IDN (30)</dt> 
<dd>libcurl lacks IDN support.</dd> 
<dt>CURLUE_TOO_LARGE (31)</dt> 
<dd>A value or data field is larger than allowed.</dd>
</dl> <h2>CURLHcode</h2>
<p>The header interface returns a <i>CURLHcode</i> to indicate when an error has occurred.</p>
<dl> 
<dt>CURLHE_OK (0)</dt> 
<dd>All fine. Proceed as usual.</dd> 
<dt>CURLHE_BADINDEX (1)</dt> 
<dd>There is no header with the requested index.</dd> 
<dt>CURLHE_MISSING (2)</dt> 
<dd>No such header exists.</dd> 
<dt>CURLHE_NOHEADERS (3)</dt> 
<dd>No headers at all have been recorded.</dd> 
<dt>CURLHE_NOREQUEST (4)</dt> 
<dd>There was no such request number.</dd> 
<dt>CURLHE_OUT_OF_MEMORY (5)</dt> 
<dd>Out of resources</dd> 
<dt>CURLHE_BAD_ARGUMENT (6)</dt> 
<dd>One or more of the given arguments are bad.</dd> 
<dt>CURLHE_NOT_BUILT_IN (7)</dt> 
<dd>HTTP support or the header API has been disabled in the build.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_strerror/">curl_easy_strerror</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_strerror/">curl_multi_strerror</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_strerror/">curl_share_strerror</a></b>(3), <b>curl_url_strerror</b>(3)</p>

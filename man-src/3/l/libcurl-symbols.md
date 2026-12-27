---
title: "libcurl-symbols(3)"
name: "libcurl-symbols"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcurl-symbols/"
description: "libcurl-symbols"
---

<h2>libcurl symbols</h2>
<p>This man page details version information for public symbols provided in the libcurl header files. This lists the first version in which the symbol was introduced and for some symbols two additional information pieces:</p>
<p>The first version in which the symbol is marked &quot;deprecated&quot; - meaning that since that version no new code should be written to use the symbol as it is marked for getting removed in a future.</p>
<p>The last version that featured the specific symbol. Using the symbol in source code makes it no longer compile error-free after that specified version.</p>
<p>This man page is automatically generated from the symbols-in-versions file.</p>
<dl> 
<dt>CURL_AT_LEAST_VERSION</dt> 
<dd>Introduced in 7.43.0.</dd> 
<dt>CURL_BLOB_COPY</dt> 
<dd>Introduced in 7.71.0.</dd> 
<dt>CURL_BLOB_NOCOPY</dt> 
<dd>Introduced in 7.71.0.</dd> 
<dt>CURL_CHUNK_BGN_FUNC_FAIL</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURL_CHUNK_BGN_FUNC_OK</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURL_CHUNK_BGN_FUNC_SKIP</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURL_CHUNK_END_FUNC_FAIL</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_end_function/">CURLOPT_CHUNK_END_FUNCTION</a>(3)</i>.</dd> 
<dt>CURL_CHUNK_END_FUNC_OK</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_end_function/">CURLOPT_CHUNK_END_FUNCTION</a>(3)</i>.</dd> 
<dt>CURL_CSELECT_ERR</dt> 
<dd>Introduced in 7.16.3. See <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i>.</dd> 
<dt>CURL_CSELECT_IN</dt> 
<dd>Introduced in 7.16.3. See <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i>.</dd> 
<dt>CURL_CSELECT_OUT</dt> 
<dd>Introduced in 7.16.3. See <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i>.</dd> 
<dt>CURL_DEPRECATED</dt> 
<dd>Introduced in 7.87.0.</dd> 
<dt>CURL_DID_MEMORY_FUNC_TYPEDEFS</dt> 
<dd>Introduced in 7.49.0.</dd> 
<dt>CURL_EASY_NONE</dt> 
<dd>Introduced in 7.14.0. Last used in 7.15.4.</dd> 
<dt>CURL_EASY_TIMEOUT</dt> 
<dd>Introduced in 7.14.0. Last used in 7.15.4.</dd> 
<dt>CURL_ERROR_SIZE</dt> 
<dd>Introduced in 7.1.</dd> 
<dt>CURL_FNMATCHFUNC_FAIL</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_fnmatch_function/">CURLOPT_FNMATCH_FUNCTION</a>(3)</i>.</dd> 
<dt>CURL_FNMATCHFUNC_MATCH</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_fnmatch_function/">CURLOPT_FNMATCH_FUNCTION</a>(3)</i>.</dd> 
<dt>CURL_FNMATCHFUNC_NOMATCH</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_fnmatch_function/">CURLOPT_FNMATCH_FUNCTION</a>(3)</i>.</dd> 
<dt>CURL_FORMADD_DISABLED</dt> 
<dd>Introduced in 7.12.1. Deprecated since 7.56.0.</dd> 
<dt>CURL_FORMADD_ILLEGAL_ARRAY</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURL_FORMADD_INCOMPLETE</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURL_FORMADD_MEMORY</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURL_FORMADD_NULL</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURL_FORMADD_OK</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURL_FORMADD_OPTION_TWICE</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURL_FORMADD_UNKNOWN_OPTION</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURL_GLOBAL_ACK_EINTR</dt> 
<dd>Introduced in 7.30.0. See <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>.</dd> 
<dt>CURL_GLOBAL_ALL</dt> 
<dd>Introduced in 7.8. See <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>.</dd> 
<dt>CURL_GLOBAL_DEFAULT</dt> 
<dd>Introduced in 7.8. See <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>.</dd> 
<dt>CURL_GLOBAL_NOTHING</dt> 
<dd>Introduced in 7.8. See <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>.</dd> 
<dt>CURL_GLOBAL_SSL</dt> 
<dd>Introduced in 7.8. See <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>.</dd> 
<dt>CURL_GLOBAL_WIN32</dt> 
<dd>Introduced in 7.8.1. See <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i>.</dd> 
<dt>CURL_HAS_DECLSPEC_ATTRIBUTE</dt> 
<dd>Introduced in 8.13.0.</dd> 
<dt>CURL_HET_DEFAULT</dt> 
<dd>Introduced in 7.59.0. See <i>CURLOPT_HAPPY_EYEBALLS_TIMEOUT_MS(3)</i>.</dd> 
<dt>CURL_HTTP_VERSION_1_0</dt> 
<dd>Introduced in 7.9.1. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURL_HTTP_VERSION_1_1</dt> 
<dd>Introduced in 7.9.1. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURL_HTTP_VERSION_2</dt> 
<dd>Introduced in 7.43.0. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURL_HTTP_VERSION_2_0</dt> 
<dd>Introduced in 7.33.0. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURL_HTTP_VERSION_2_PRIOR_KNOWLEDGE</dt> 
<dd>Introduced in 7.49.0. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURL_HTTP_VERSION_2TLS</dt> 
<dd>Introduced in 7.47.0. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURL_HTTP_VERSION_3</dt> 
<dd>Introduced in 7.66.0. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURL_HTTP_VERSION_3ONLY</dt> 
<dd>Introduced in 7.88.0. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURL_HTTP_VERSION_NONE</dt> 
<dd>Introduced in 7.9.1. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURL_HTTPPOST_BUFFER</dt> 
<dd>Introduced in 7.46.0. See <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>.</dd> 
<dt>CURL_HTTPPOST_CALLBACK</dt> 
<dd>Introduced in 7.46.0. See <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>.</dd> 
<dt>CURL_HTTPPOST_FILENAME</dt> 
<dd>Introduced in 7.46.0. See <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>.</dd> 
<dt>CURL_HTTPPOST_LARGE</dt> 
<dd>Introduced in 7.46.0. See <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>.</dd> 
<dt>CURL_HTTPPOST_PTRBUFFER</dt> 
<dd>Introduced in 7.46.0. See <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>.</dd> 
<dt>CURL_HTTPPOST_PTRCONTENTS</dt> 
<dd>Introduced in 7.46.0. See <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>.</dd> 
<dt>CURL_HTTPPOST_PTRNAME</dt> 
<dd>Introduced in 7.46.0. See <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>.</dd> 
<dt>CURL_HTTPPOST_READFILE</dt> 
<dd>Introduced in 7.46.0. See <i><a href="/docs/linux/man/3-curl_formadd/">curl_formadd</a>(3)</i>.</dd> 
<dt>CURL_IGNORE_DEPRECATION</dt> 
<dd>Introduced in 7.87.0.</dd> 
<dt>CURL_IPRESOLVE_V4</dt> 
<dd>Introduced in 7.10.8. See <i><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a>(3)</i>.</dd> 
<dt>CURL_IPRESOLVE_V6</dt> 
<dd>Introduced in 7.10.8. See <i><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a>(3)</i>.</dd> 
<dt>CURL_IPRESOLVE_WHATEVER</dt> 
<dd>Introduced in 7.10.8. See <i><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a>(3)</i>.</dd> 
<dt>CURL_ISOCPP</dt> 
<dd>Introduced in 7.10.2. Last used in 8.14.1.</dd> 
<dt>CURL_LOCK_ACCESS_NONE</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_ACCESS_SHARED</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_ACCESS_SINGLE</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_DATA_CONNECT</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_DATA_COOKIE</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_DATA_DNS</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_DATA_HSTS</dt> 
<dd>Introduced in 7.88.0. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_DATA_NONE</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_DATA_PSL</dt> 
<dd>Introduced in 7.61.0. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_DATA_SHARE</dt> 
<dd>Introduced in 7.10.4. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_DATA_SSL_SESSION</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURL_LOCK_TYPE_CONNECT</dt> 
<dd>Introduced in 7.10. Last used in 7.10.2.</dd> 
<dt>CURL_LOCK_TYPE_COOKIE</dt> 
<dd>Introduced in 7.10. Last used in 7.10.2.</dd> 
<dt>CURL_LOCK_TYPE_DNS</dt> 
<dd>Introduced in 7.10. Last used in 7.10.2.</dd> 
<dt>CURL_LOCK_TYPE_NONE</dt> 
<dd>Introduced in 7.10. Last used in 7.10.2.</dd> 
<dt>CURL_LOCK_TYPE_SSL_SESSION</dt> 
<dd>Introduced in 7.10. Last used in 7.10.2.</dd> 
<dt>CURL_MAX_HTTP_HEADER</dt> 
<dd>Introduced in 7.19.7.</dd> 
<dt>CURL_MAX_READ_SIZE</dt> 
<dd>Introduced in 7.53.0.</dd> 
<dt>CURL_MAX_WRITE_SIZE</dt> 
<dd>Introduced in 7.9.7.</dd> 
<dt>CURL_NETRC_IGNORED</dt> 
<dd>Introduced in 7.9.8.</dd> 
<dt>CURL_NETRC_OPTIONAL</dt> 
<dd>Introduced in 7.9.8.</dd> 
<dt>CURL_NETRC_REQUIRED</dt> 
<dd>Introduced in 7.9.8.</dd> 
<dt>CURL_POLL_IN</dt> 
<dd>Introduced in 7.14.0. See <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i>.</dd> 
<dt>CURL_POLL_INOUT</dt> 
<dd>Introduced in 7.14.0. See <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i>.</dd> 
<dt>CURL_POLL_NONE</dt> 
<dd>Introduced in 7.14.0. See <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i>.</dd> 
<dt>CURL_POLL_OUT</dt> 
<dd>Introduced in 7.14.0. See <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i>.</dd> 
<dt>CURL_POLL_REMOVE</dt> 
<dd>Introduced in 7.14.0. See <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i>.</dd> 
<dt>CURL_PREREQFUNC_ABORT</dt> 
<dd>Introduced in 7.79.0.</dd> 
<dt>CURL_PREREQFUNC_OK</dt> 
<dd>Introduced in 7.79.0.</dd> 
<dt>CURL_PROGRESS_BAR</dt> 
<dd>Introduced in 7.1.1. Last used in 7.4.1.</dd> 
<dt>CURL_PROGRESS_STATS</dt> 
<dd>Introduced in 7.1.1. Last used in 7.4.1.</dd> 
<dt>CURL_PROGRESSFUNC_CONTINUE</dt> 
<dd>Introduced in 7.68.0.</dd> 
<dt>CURL_PULL_SYS_POLL_H</dt> 
<dd>Introduced in 7.56.0.</dd> 
<dt>CURL_PUSH_DENY</dt> 
<dd>Introduced in 7.44.0.</dd> 
<dt>CURL_PUSH_ERROROUT</dt> 
<dd>Introduced in 7.72.0.</dd> 
<dt>CURL_PUSH_OK</dt> 
<dd>Introduced in 7.44.0.</dd> 
<dt>CURL_READFUNC_ABORT</dt> 
<dd>Introduced in 7.12.1.</dd> 
<dt>CURL_READFUNC_PAUSE</dt> 
<dd>Introduced in 7.18.0.</dd> 
<dt>CURL_REDIR_GET_ALL</dt> 
<dd>Introduced in 7.19.1.</dd> 
<dt>CURL_REDIR_POST_301</dt> 
<dd>Introduced in 7.19.1. See <i><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a>(3)</i>.</dd> 
<dt>CURL_REDIR_POST_302</dt> 
<dd>Introduced in 7.19.1. See <i><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a>(3)</i>.</dd> 
<dt>CURL_REDIR_POST_303</dt> 
<dd>Introduced in 7.26.0. See <i><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a>(3)</i>.</dd> 
<dt>CURL_REDIR_POST_ALL</dt> 
<dd>Introduced in 7.19.1. See <i><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_ANNOUNCE</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_DESCRIBE</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_GET_PARAMETER</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_NONE</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_OPTIONS</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_PAUSE</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_PLAY</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_RECEIVE</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_RECORD</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_SET_PARAMETER</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_SETUP</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_RTSPREQ_TEARDOWN</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURL_SEEKFUNC_CANTSEEK</dt> 
<dd>Introduced in 7.19.5. See <i><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a>(3)</i>.</dd> 
<dt>CURL_SEEKFUNC_FAIL</dt> 
<dd>Introduced in 7.19.5. See <i><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a>(3)</i>.</dd> 
<dt>CURL_SEEKFUNC_OK</dt> 
<dd>Introduced in 7.19.5. See <i><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a>(3)</i>.</dd> 
<dt>CURL_SOCKET_BAD</dt> 
<dd>Introduced in 7.14.0.</dd> 
<dt>CURL_SOCKET_TIMEOUT</dt> 
<dd>Introduced in 7.14.0.</dd> 
<dt>CURL_SOCKOPT_ALREADY_CONNECTED</dt> 
<dd>Introduced in 7.21.5.</dd> 
<dt>CURL_SOCKOPT_ERROR</dt> 
<dd>Introduced in 7.21.5.</dd> 
<dt>CURL_SOCKOPT_OK</dt> 
<dd>Introduced in 7.21.5.</dd> 
<dt>CURL_SSLVERSION_DEFAULT</dt> 
<dd>Introduced in 7.9.2. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_MAX_DEFAULT</dt> 
<dd>Introduced in 7.54.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_MAX_NONE</dt> 
<dd>Introduced in 7.54.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_0</dt> 
<dd>Introduced in 7.54.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_1</dt> 
<dd>Introduced in 7.54.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_2</dt> 
<dd>Introduced in 7.54.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_3</dt> 
<dd>Introduced in 7.54.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_SSLv2</dt> 
<dd>Introduced in 7.9.2. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_SSLv3</dt> 
<dd>Introduced in 7.9.2. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_TLSv1</dt> 
<dd>Introduced in 7.9.2. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_TLSv1_0</dt> 
<dd>Introduced in 7.34.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_TLSv1_1</dt> 
<dd>Introduced in 7.34.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_TLSv1_2</dt> 
<dd>Introduced in 7.34.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_SSLVERSION_TLSv1_3</dt> 
<dd>Introduced in 7.52.0. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURL_STRICTER</dt> 
<dd>Introduced in 7.50.2.</dd> 
<dt>CURL_TIMECOND_IFMODSINCE</dt> 
<dd>Introduced in 7.9.7. See <i><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a>(3)</i>.</dd> 
<dt>CURL_TIMECOND_IFUNMODSINCE</dt> 
<dd>Introduced in 7.9.7. See <i><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a>(3)</i>.</dd> 
<dt>CURL_TIMECOND_LASTMOD</dt> 
<dd>Introduced in 7.9.7. See <i><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a>(3)</i>.</dd> 
<dt>CURL_TIMECOND_NONE</dt> 
<dd>Introduced in 7.9.7. See <i><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a>(3)</i>.</dd> 
<dt>CURL_TLSAUTH_NONE</dt> 
<dd>Introduced in 7.21.4.</dd> 
<dt>CURL_TLSAUTH_SRP</dt> 
<dd>Introduced in 7.21.4.</dd> 
<dt>CURL_TRAILERFUNC_ABORT</dt> 
<dd>Introduced in 7.64.0. See <i>CURLOPT_TRAILERFUNCTION(3)</i>.</dd> 
<dt>CURL_TRAILERFUNC_OK</dt> 
<dd>Introduced in 7.64.0. See <i>CURLOPT_TRAILERFUNCTION(3)</i>.</dd> 
<dt>CURL_UPKEEP_INTERVAL_DEFAULT</dt> 
<dd>Introduced in 7.62.0.</dd> 
<dt>CURL_VERSION_ALTSVC</dt> 
<dd>Introduced in 7.64.1. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_ASYNCHDNS</dt> 
<dd>Introduced in 7.10.7. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_BITS</dt> 
<dd>Introduced in 7.43.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_BROTLI</dt> 
<dd>Introduced in 7.57.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_CONV</dt> 
<dd>Introduced in 7.15.4. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_CURLDEBUG</dt> 
<dd>Introduced in 7.19.6. Deprecated since 8.19.0.</dd> 
<dt>CURL_VERSION_DEBUG</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_GSASL</dt> 
<dd>Introduced in 7.76.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_GSSAPI</dt> 
<dd>Introduced in 7.38.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_GSSNEGOTIATE</dt> 
<dd>Introduced in 7.10.6. Deprecated since 7.38.0.</dd> 
<dt>CURL_VERSION_HSTS</dt> 
<dd>Introduced in 7.74.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_HTTP2</dt> 
<dd>Introduced in 7.33.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_HTTP3</dt> 
<dd>Introduced in 7.66.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_HTTPS_PROXY</dt> 
<dd>Introduced in 7.52.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_IDN</dt> 
<dd>Introduced in 7.12.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_IPV6</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_KERBEROS4</dt> 
<dd>Introduced in 7.10. Deprecated since 7.33.0.</dd> 
<dt>CURL_VERSION_KERBEROS5</dt> 
<dd>Introduced in 7.40.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_LARGEFILE</dt> 
<dd>Introduced in 7.11.1. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_LIBZ</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_MULTI_SSL</dt> 
<dd>Introduced in 7.56.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_NTLM</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_NTLM_WB</dt> 
<dd>Introduced in 7.22.0. Deprecated since 8.8.0.</dd> 
<dt>CURL_VERSION_PSL</dt> 
<dd>Introduced in 7.47.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_SPNEGO</dt> 
<dd>Introduced in 7.10.8. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_SSL</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_SSPI</dt> 
<dd>Introduced in 7.13.2. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_THREADSAFE</dt> 
<dd>Introduced in 7.84.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_TLSAUTH_SRP</dt> 
<dd>Introduced in 7.21.4. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_UNICODE</dt> 
<dd>Introduced in 7.72.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_UNIX_SOCKETS</dt> 
<dd>Introduced in 7.40.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_VERSION_ZSTD</dt> 
<dd>Introduced in 7.72.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURL_WAIT_POLLIN</dt> 
<dd>Introduced in 7.28.0.</dd> 
<dt>CURL_WAIT_POLLOUT</dt> 
<dd>Introduced in 7.28.0.</dd> 
<dt>CURL_WAIT_POLLPRI</dt> 
<dd>Introduced in 7.28.0.</dd> 
<dt>CURL_WIN32</dt> 
<dd>Introduced in 7.69.0. Last used in 8.5.0.</dd> 
<dt>CURL_WRITEFUNC_ERROR</dt> 
<dd>Introduced in 7.87.0.</dd> 
<dt>CURL_WRITEFUNC_PAUSE</dt> 
<dd>Introduced in 7.18.0.</dd> 
<dt>CURL_ZERO_TERMINATED</dt> 
<dd>Introduced in 7.56.0.</dd> 
<dt>CURLALTSVC_H1</dt> 
<dd>Introduced in 7.64.1. See <i>CURLOPT_ALTSVC_CTRL(3)</i>.</dd> 
<dt>CURLALTSVC_H2</dt> 
<dd>Introduced in 7.64.1. See <i>CURLOPT_ALTSVC_CTRL(3)</i>.</dd> 
<dt>CURLALTSVC_H3</dt> 
<dd>Introduced in 7.64.1. See <i>CURLOPT_ALTSVC_CTRL(3)</i>.</dd> 
<dt>CURLALTSVC_READONLYFILE</dt> 
<dd>Introduced in 7.64.1. See <i>CURLOPT_ALTSVC_CTRL(3)</i>.</dd> 
<dt>CURLAUTH_ANY</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_ANYSAFE</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_AWS_SIGV4</dt> 
<dd>Introduced in 7.75.0. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_BASIC</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_BEARER</dt> 
<dd>Introduced in 7.61.0. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_DIGEST</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_DIGEST_IE</dt> 
<dd>Introduced in 7.19.3. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_GSSAPI</dt> 
<dd>Introduced in 7.55.0. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_GSSNEGOTIATE</dt> 
<dd>Introduced in 7.10.6. Deprecated since 7.38.0.</dd> 
<dt>CURLAUTH_NEGOTIATE</dt> 
<dd>Introduced in 7.38.0. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_NONE</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_NTLM</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLAUTH_NTLM_WB</dt> 
<dd>Introduced in 7.22.0. Deprecated since 8.8.0.</dd> 
<dt>CURLAUTH_ONLY</dt> 
<dd>Introduced in 7.21.3. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLCLOSEPOLICY_CALLBACK</dt> 
<dd>Introduced in 7.7. Deprecated since 7.16.1.</dd> 
<dt>CURLCLOSEPOLICY_LEAST_RECENTLY_USED</dt> 
<dd>Introduced in 7.7. Deprecated since 7.16.1.</dd> 
<dt>CURLCLOSEPOLICY_LEAST_TRAFFIC</dt> 
<dd>Introduced in 7.7. Deprecated since 7.16.1.</dd> 
<dt>CURLCLOSEPOLICY_NONE</dt> 
<dd>Introduced in 7.7. Deprecated since 7.16.1.</dd> 
<dt>CURLCLOSEPOLICY_OLDEST</dt> 
<dd>Introduced in 7.7. Deprecated since 7.16.1.</dd> 
<dt>CURLCLOSEPOLICY_SLOWEST</dt> 
<dd>Introduced in 7.7. Deprecated since 7.16.1.</dd> 
<dt>CURLE_ABORTED_BY_CALLBACK</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_AGAIN</dt> 
<dd>Introduced in 7.18.2. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_ALREADY_COMPLETE</dt> 
<dd>Introduced in 7.7.2. Deprecated since 7.8.</dd> 
<dt>CURLE_AUTH_ERROR</dt> 
<dd>Introduced in 7.66.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_BAD_CALLING_ORDER</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_BAD_CONTENT_ENCODING</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_BAD_DOWNLOAD_RESUME</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_BAD_FUNCTION_ARGUMENT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_BAD_PASSWORD_ENTERED</dt> 
<dd>Introduced in 7.4.2. Deprecated since 7.17.0.</dd> 
<dt>CURLE_CHUNK_FAILED</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_CONV_FAILED</dt> 
<dd>Introduced in 7.15.4. Deprecated since 7.82.0.</dd> 
<dt>CURLE_CONV_REQD</dt> 
<dd>Introduced in 7.15.4. Deprecated since 7.82.0.</dd> 
<dt>CURLE_COULDNT_CONNECT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_COULDNT_RESOLVE_HOST</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_COULDNT_RESOLVE_PROXY</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_ECH_REQUIRED</dt> 
<dd>Introduced in 8.8.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FAILED_INIT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FILE_COULDNT_READ_FILE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FILESIZE_EXCEEDED</dt> 
<dd>Introduced in 7.10.8. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_ACCEPT_FAILED</dt> 
<dd>Introduced in 7.24.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_ACCEPT_TIMEOUT</dt> 
<dd>Introduced in 7.24.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_ACCESS_DENIED</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FTP_BAD_DOWNLOAD_RESUME</dt> 
<dd>Introduced in 7.1. Deprecated since 7.1.</dd> 
<dt>CURLE_FTP_BAD_FILE_LIST</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_CANT_GET_HOST</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_CANT_RECONNECT</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FTP_COULDNT_GET_SIZE</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FTP_COULDNT_RETR_FILE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_COULDNT_SET_ASCII</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FTP_COULDNT_SET_BINARY</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FTP_COULDNT_SET_TYPE</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_COULDNT_STOR_FILE</dt> 
<dd>Introduced in 7.1. Deprecated since 7.16.3.</dd> 
<dt>CURLE_FTP_COULDNT_USE_REST</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_PARTIAL_FILE</dt> 
<dd>Introduced in 7.1. Deprecated since 7.1.</dd> 
<dt>CURLE_FTP_PORT_FAILED</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_PRET_FAILED</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_QUOTE_ERROR</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FTP_SSL_FAILED</dt> 
<dd>Introduced in 7.11.0. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FTP_USER_PASSWORD_INCORRECT</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FTP_WEIRD_227_FORMAT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_WEIRD_PASS_REPLY</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_WEIRD_PASV_REPLY</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_FTP_WEIRD_SERVER_REPLY</dt> 
<dd>Introduced in 7.1. Deprecated since 7.51.0.</dd> 
<dt>CURLE_FTP_WEIRD_USER_REPLY</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FTP_WRITE_ERROR</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_FUNCTION_NOT_FOUND</dt> 
<dd>Introduced in 7.1. Deprecated since 7.53.0.</dd> 
<dt>CURLE_GOT_NOTHING</dt> 
<dd>Introduced in 7.9.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_HTTP2</dt> 
<dd>Introduced in 7.38.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_HTTP2_STREAM</dt> 
<dd>Introduced in 7.49.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_HTTP3</dt> 
<dd>Introduced in 7.68.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_HTTP_NOT_FOUND</dt> 
<dd>Introduced in 7.1. Deprecated since 7.10.3.</dd> 
<dt>CURLE_HTTP_PORT_FAILED</dt> 
<dd>Introduced in 7.3. Deprecated since 7.12.0.</dd> 
<dt>CURLE_HTTP_POST_ERROR</dt> 
<dd>Introduced in 7.1. Deprecated since 7.56.0.</dd> 
<dt>CURLE_HTTP_RANGE_ERROR</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_HTTP_RETURNED_ERROR</dt> 
<dd>Introduced in 7.10.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_INTERFACE_FAILED</dt> 
<dd>Introduced in 7.12.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_LDAP_CANNOT_BIND</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_LDAP_INVALID_URL</dt> 
<dd>Introduced in 7.10.8. Deprecated since 7.82.0.</dd> 
<dt>CURLE_LDAP_SEARCH_FAILED</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_LIBRARY_NOT_FOUND</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_LOGIN_DENIED</dt> 
<dd>Introduced in 7.13.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_MALFORMAT_USER</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_NO_CONNECTION_AVAILABLE</dt> 
<dd>Introduced in 7.30.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_NOT_BUILT_IN</dt> 
<dd>Introduced in 7.21.5. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_OK</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_OPERATION_TIMEDOUT</dt> 
<dd>Introduced in 7.10.2. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_OPERATION_TIMEOUTED</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_OUT_OF_MEMORY</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_PARTIAL_FILE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_PEER_FAILED_VERIFICATION</dt> 
<dd>Introduced in 7.17.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_PROXY</dt> 
<dd>Introduced in 7.73.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_QUIC_CONNECT_ERROR</dt> 
<dd>Introduced in 7.69.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_QUOTE_ERROR</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_RANGE_ERROR</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_READ_ERROR</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_RECURSIVE_API_CALL</dt> 
<dd>Introduced in 7.59.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_RECV_ERROR</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_REMOTE_ACCESS_DENIED</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_REMOTE_DISK_FULL</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_REMOTE_FILE_EXISTS</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_REMOTE_FILE_NOT_FOUND</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_RTSP_CSEQ_ERROR</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_RTSP_SESSION_ERROR</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SEND_ERROR</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SEND_FAIL_REWIND</dt> 
<dd>Introduced in 7.12.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SETOPT_OPTION_SYNTAX</dt> 
<dd>Introduced in 7.78.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SHARE_IN_USE</dt> 
<dd>Introduced in 7.9.6. Deprecated since 7.17.0.</dd> 
<dt>CURLE_SSH</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_CACERT</dt> 
<dd>Introduced in 7.10. Deprecated since 7.62.0.</dd> 
<dt>CURLE_SSL_CACERT_BADFILE</dt> 
<dd>Introduced in 7.16.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_CERTPROBLEM</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_CIPHER</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_CLIENTCERT</dt> 
<dd>Introduced in 7.77.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_CONNECT_ERROR</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_CRL_BADFILE</dt> 
<dd>Introduced in 7.19.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_ENGINE_INITFAILED</dt> 
<dd>Introduced in 7.12.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_ENGINE_NOTFOUND</dt> 
<dd>Introduced in 7.9.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_ENGINE_SETFAILED</dt> 
<dd>Introduced in 7.9.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_INVALIDCERTSTATUS</dt> 
<dd>Introduced in 7.41.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_ISSUER_ERROR</dt> 
<dd>Introduced in 7.19.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_PEER_CERTIFICATE</dt> 
<dd>Introduced in 7.8. Deprecated since 7.17.1.</dd> 
<dt>CURLE_SSL_PINNEDPUBKEYNOTMATCH</dt> 
<dd>Introduced in 7.39.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_SSL_SHUTDOWN_FAILED</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_TELNET_OPTION_SYNTAX</dt> 
<dd>Introduced in 7.7. Deprecated since 7.78.0.</dd> 
<dt>CURLE_TFTP_DISKFULL</dt> 
<dd>Introduced in 7.15.0. Deprecated since 7.17.0.</dd> 
<dt>CURLE_TFTP_EXISTS</dt> 
<dd>Introduced in 7.15.0. Deprecated since 7.17.0.</dd> 
<dt>CURLE_TFTP_ILLEGAL</dt> 
<dd>Introduced in 7.15.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_TFTP_NOSUCHUSER</dt> 
<dd>Introduced in 7.15.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_TFTP_NOTFOUND</dt> 
<dd>Introduced in 7.15.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_TFTP_PERM</dt> 
<dd>Introduced in 7.15.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_TFTP_UNKNOWNID</dt> 
<dd>Introduced in 7.15.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_TOO_LARGE</dt> 
<dd>Introduced in 8.6.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_TOO_MANY_REDIRECTS</dt> 
<dd>Introduced in 7.5. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_UNKNOWN_OPTION</dt> 
<dd>Introduced in 7.21.5. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_UNKNOWN_TELNET_OPTION</dt> 
<dd>Introduced in 7.7. Deprecated since 7.21.5.</dd> 
<dt>CURLE_UNRECOVERABLE_POLL</dt> 
<dd>Introduced in 7.84.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_UNSUPPORTED_PROTOCOL</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_UPLOAD_FAILED</dt> 
<dd>Introduced in 7.16.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_URL_MALFORMAT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_URL_MALFORMAT_USER</dt> 
<dd>Introduced in 7.1. Deprecated since 7.17.0.</dd> 
<dt>CURLE_USE_SSL_FAILED</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_WEIRD_SERVER_REPLY</dt> 
<dd>Introduced in 7.51.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLE_WRITE_ERROR</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLFILETYPE_DEVICE_BLOCK</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFILETYPE_DEVICE_CHAR</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFILETYPE_DIRECTORY</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFILETYPE_DOOR</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFILETYPE_FILE</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFILETYPE_NAMEDPIPE</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFILETYPE_SOCKET</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFILETYPE_SYMLINK</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFILETYPE_UNKNOWN</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFINFOFLAG_KNOWN_FILENAME</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFINFOFLAG_KNOWN_FILETYPE</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFINFOFLAG_KNOWN_GID</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFINFOFLAG_KNOWN_HLINKCOUNT</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFINFOFLAG_KNOWN_PERM</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFINFOFLAG_KNOWN_SIZE</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFINFOFLAG_KNOWN_TIME</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFINFOFLAG_KNOWN_UID</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLFOLLOW_ALL</dt> 
<dd>Introduced in 8.13.0.</dd> 
<dt>CURLFOLLOW_FIRSTONLY</dt> 
<dd>Introduced in 8.13.0.</dd> 
<dt>CURLFOLLOW_OBEYCODE</dt> 
<dd>Introduced in 8.13.0.</dd> 
<dt>CURLFORM_ARRAY</dt> 
<dd>Introduced in 7.9.1. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_ARRAY_END</dt> 
<dd>Introduced in 7.9.1. Deprecated since 7.9.5.</dd> 
<dt>CURLFORM_ARRAY_START</dt> 
<dd>Introduced in 7.9.1. Deprecated since 7.9.5.</dd> 
<dt>CURLFORM_BUFFER</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_BUFFERLENGTH</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_BUFFERPTR</dt> 
<dd>Introduced in 7.9.8. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_CONTENTHEADER</dt> 
<dd>Introduced in 7.9.3. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_CONTENTLEN</dt> 
<dd>Introduced in 7.46.0. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_CONTENTSLENGTH</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_CONTENTTYPE</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_COPYCONTENTS</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_COPYNAME</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_END</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_FILE</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_FILECONTENT</dt> 
<dd>Introduced in 7.9.1. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_FILENAME</dt> 
<dd>Introduced in 7.9.6. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_NAMELENGTH</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_NOTHING</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_PTRCONTENTS</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_PTRNAME</dt> 
<dd>Introduced in 7.9. Deprecated since 7.56.0.</dd> 
<dt>CURLFORM_STREAM</dt> 
<dd>Introduced in 7.18.2. Deprecated since 7.56.0.</dd> 
<dt>CURLFTP_CREATE_DIR</dt> 
<dd>Introduced in 7.19.4. See <i><a href="/docs/linux/man/3-curlopt_ftp_create_missing_dirs/">CURLOPT_FTP_CREATE_MISSING_DIRS</a>(3)</i>.</dd> 
<dt>CURLFTP_CREATE_DIR_NONE</dt> 
<dd>Introduced in 7.19.4. See <i><a href="/docs/linux/man/3-curlopt_ftp_create_missing_dirs/">CURLOPT_FTP_CREATE_MISSING_DIRS</a>(3)</i>.</dd> 
<dt>CURLFTP_CREATE_DIR_RETRY</dt> 
<dd>Introduced in 7.19.4. See <i><a href="/docs/linux/man/3-curlopt_ftp_create_missing_dirs/">CURLOPT_FTP_CREATE_MISSING_DIRS</a>(3)</i>.</dd> 
<dt>CURLFTPAUTH_DEFAULT</dt> 
<dd>Introduced in 7.12.2. See <i><a href="/docs/linux/man/3-curlopt_ftpsslauth/">CURLOPT_FTPSSLAUTH</a>(3)</i>.</dd> 
<dt>CURLFTPAUTH_SSL</dt> 
<dd>Introduced in 7.12.2. See <i><a href="/docs/linux/man/3-curlopt_ftpsslauth/">CURLOPT_FTPSSLAUTH</a>(3)</i>.</dd> 
<dt>CURLFTPAUTH_TLS</dt> 
<dd>Introduced in 7.12.2. See <i><a href="/docs/linux/man/3-curlopt_ftpsslauth/">CURLOPT_FTPSSLAUTH</a>(3)</i>.</dd> 
<dt>CURLFTPMETHOD_DEFAULT</dt> 
<dd>Introduced in 7.15.3. See <i><a href="/docs/linux/man/3-curlopt_ftp_filemethod/">CURLOPT_FTP_FILEMETHOD</a>(3)</i>.</dd> 
<dt>CURLFTPMETHOD_MULTICWD</dt> 
<dd>Introduced in 7.15.3. See <i><a href="/docs/linux/man/3-curlopt_ftp_filemethod/">CURLOPT_FTP_FILEMETHOD</a>(3)</i>.</dd> 
<dt>CURLFTPMETHOD_NOCWD</dt> 
<dd>Introduced in 7.15.3. See <i><a href="/docs/linux/man/3-curlopt_ftp_filemethod/">CURLOPT_FTP_FILEMETHOD</a>(3)</i>.</dd> 
<dt>CURLFTPMETHOD_SINGLECWD</dt> 
<dd>Introduced in 7.15.3. See <i><a href="/docs/linux/man/3-curlopt_ftp_filemethod/">CURLOPT_FTP_FILEMETHOD</a>(3)</i>.</dd> 
<dt>CURLFTPSSL_ALL</dt> 
<dd>Introduced in 7.11.0. Deprecated since 7.17.0.</dd> 
<dt>CURLFTPSSL_CCC_ACTIVE</dt> 
<dd>Introduced in 7.16.2. See <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>.</dd> 
<dt>CURLFTPSSL_CCC_NONE</dt> 
<dd>Introduced in 7.16.2. See <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>.</dd> 
<dt>CURLFTPSSL_CCC_PASSIVE</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>.</dd> 
<dt>CURLFTPSSL_CONTROL</dt> 
<dd>Introduced in 7.11.0. Deprecated since 7.17.0.</dd> 
<dt>CURLFTPSSL_NONE</dt> 
<dd>Introduced in 7.11.0. Deprecated since 7.17.0.</dd> 
<dt>CURLFTPSSL_TRY</dt> 
<dd>Introduced in 7.11.0. Deprecated since 7.17.0.</dd> 
<dt>CURLGSSAPI_DELEGATION_FLAG</dt> 
<dd>Introduced in 7.22.0. See <i><a href="/docs/linux/man/3-curlopt_gssapi_delegation/">CURLOPT_GSSAPI_DELEGATION</a>(3)</i>.</dd> 
<dt>CURLGSSAPI_DELEGATION_NONE</dt> 
<dd>Introduced in 7.22.0. See <i><a href="/docs/linux/man/3-curlopt_gssapi_delegation/">CURLOPT_GSSAPI_DELEGATION</a>(3)</i>.</dd> 
<dt>CURLGSSAPI_DELEGATION_POLICY_FLAG</dt> 
<dd>Introduced in 7.22.0. See <i><a href="/docs/linux/man/3-curlopt_gssapi_delegation/">CURLOPT_GSSAPI_DELEGATION</a>(3)</i>.</dd> 
<dt>CURLH_1XX</dt> 
<dd>Introduced in 7.83.0. See <i>curl_easy_header(3)</i>.</dd> 
<dt>CURLH_CONNECT</dt> 
<dd>Introduced in 7.83.0. See <i>curl_easy_header(3)</i>.</dd> 
<dt>CURLH_HEADER</dt> 
<dd>Introduced in 7.83.0. See <i>curl_easy_header(3)</i>.</dd> 
<dt>CURLH_PSEUDO</dt> 
<dd>Introduced in 7.83.0. See <i>curl_easy_header(3)</i>.</dd> 
<dt>CURLH_TRAILER</dt> 
<dd>Introduced in 7.83.0. See <i>curl_easy_header(3)</i>.</dd> 
<dt>CURLHE_BAD_ARGUMENT</dt> 
<dd>Introduced in 7.83.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLHE_BADINDEX</dt> 
<dd>Introduced in 7.83.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLHE_MISSING</dt> 
<dd>Introduced in 7.83.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLHE_NOHEADERS</dt> 
<dd>Introduced in 7.83.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLHE_NOREQUEST</dt> 
<dd>Introduced in 7.83.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLHE_NOT_BUILT_IN</dt> 
<dd>Introduced in 7.83.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLHE_OK</dt> 
<dd>Introduced in 7.83.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLHE_OUT_OF_MEMORY</dt> 
<dd>Introduced in 7.83.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLHEADER_SEPARATE</dt> 
<dd>Introduced in 7.37.0. See <i><a href="/docs/linux/man/3-curlopt_headeropt/">CURLOPT_HEADEROPT</a>(3)</i>.</dd> 
<dt>CURLHEADER_UNIFIED</dt> 
<dd>Introduced in 7.37.0. See <i><a href="/docs/linux/man/3-curlopt_headeropt/">CURLOPT_HEADEROPT</a>(3)</i>.</dd> 
<dt>CURLHSTS_ENABLE</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTS_CTRL(3)</i>.</dd> 
<dt>CURLHSTS_READONLYFILE</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTS_CTRL(3)</i>.</dd> 
<dt>CURLINFO_ACTIVESOCKET</dt> 
<dd>Introduced in 7.45.0.</dd> 
<dt>CURLINFO_APPCONNECT_TIME</dt> 
<dd>Introduced in 7.19.0.</dd> 
<dt>CURLINFO_APPCONNECT_TIME_T</dt> 
<dd>Introduced in 7.61.0.</dd> 
<dt>CURLINFO_CAINFO</dt> 
<dd>Introduced in 7.84.0.</dd> 
<dt>CURLINFO_CAPATH</dt> 
<dd>Introduced in 7.84.0.</dd> 
<dt>CURLINFO_CERTINFO</dt> 
<dd>Introduced in 7.19.1.</dd> 
<dt>CURLINFO_CONDITION_UNMET</dt> 
<dd>Introduced in 7.19.4.</dd> 
<dt>CURLINFO_CONN_ID</dt> 
<dd>Introduced in 8.2.0.</dd> 
<dt>CURLINFO_CONNECT_TIME</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_CONNECT_TIME_T</dt> 
<dd>Introduced in 7.61.0.</dd> 
<dt>CURLINFO_CONTENT_LENGTH_DOWNLOAD</dt> 
<dd>Introduced in 7.6.1. Deprecated since 7.55.0.</dd> 
<dt>CURLINFO_CONTENT_LENGTH_DOWNLOAD_T</dt> 
<dd>Introduced in 7.55.0.</dd> 
<dt>CURLINFO_CONTENT_LENGTH_UPLOAD</dt> 
<dd>Introduced in 7.6.1. Deprecated since 7.55.0.</dd> 
<dt>CURLINFO_CONTENT_LENGTH_UPLOAD_T</dt> 
<dd>Introduced in 7.55.0.</dd> 
<dt>CURLINFO_CONTENT_TYPE</dt> 
<dd>Introduced in 7.9.4.</dd> 
<dt>CURLINFO_COOKIELIST</dt> 
<dd>Introduced in 7.14.1.</dd> 
<dt>CURLINFO_DATA_IN</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</dd> 
<dt>CURLINFO_DATA_OUT</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</dd> 
<dt>CURLINFO_DOUBLE</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_EARLYDATA_SENT_T</dt> 
<dd>Introduced in 8.11.0.</dd> 
<dt>CURLINFO_EFFECTIVE_METHOD</dt> 
<dd>Introduced in 7.72.0.</dd> 
<dt>CURLINFO_EFFECTIVE_URL</dt> 
<dd>Introduced in 7.4.</dd> 
<dt>CURLINFO_END</dt> 
<dd>Introduced in 7.9.6.</dd> 
<dt>CURLINFO_FILETIME</dt> 
<dd>Introduced in 7.5.</dd> 
<dt>CURLINFO_FILETIME_T</dt> 
<dd>Introduced in 7.59.0.</dd> 
<dt>CURLINFO_FTP_ENTRY_PATH</dt> 
<dd>Introduced in 7.15.4.</dd> 
<dt>CURLINFO_HEADER_IN</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</dd> 
<dt>CURLINFO_HEADER_OUT</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</dd> 
<dt>CURLINFO_HEADER_SIZE</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_HTTP_CODE</dt> 
<dd>Introduced in 7.4.1. Deprecated since 7.10.8.</dd> 
<dt>CURLINFO_HTTP_CONNECTCODE</dt> 
<dd>Introduced in 7.10.7.</dd> 
<dt>CURLINFO_HTTP_VERSION</dt> 
<dd>Introduced in 7.50.0.</dd> 
<dt>CURLINFO_HTTPAUTH_AVAIL</dt> 
<dd>Introduced in 7.10.8.</dd> 
<dt>CURLINFO_HTTPAUTH_USED</dt> 
<dd>Introduced in 8.12.0.</dd> 
<dt>CURLINFO_LASTONE</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_LASTSOCKET</dt> 
<dd>Introduced in 7.15.2. Deprecated since 7.45.0.</dd> 
<dt>CURLINFO_LOCAL_IP</dt> 
<dd>Introduced in 7.21.0.</dd> 
<dt>CURLINFO_LOCAL_PORT</dt> 
<dd>Introduced in 7.21.0.</dd> 
<dt>CURLINFO_LONG</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_MASK</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_NAMELOOKUP_TIME</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_NAMELOOKUP_TIME_T</dt> 
<dd>Introduced in 7.61.0.</dd> 
<dt>CURLINFO_NONE</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_NUM_CONNECTS</dt> 
<dd>Introduced in 7.12.3.</dd> 
<dt>CURLINFO_OFF_T</dt> 
<dd>Introduced in 7.55.0.</dd> 
<dt>CURLINFO_OS_ERRNO</dt> 
<dd>Introduced in 7.12.2.</dd> 
<dt>CURLINFO_POSTTRANSFER_TIME_T</dt> 
<dd>Introduced in 8.10.0.</dd> 
<dt>CURLINFO_PRETRANSFER_TIME</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_PRETRANSFER_TIME_T</dt> 
<dd>Introduced in 7.61.0.</dd> 
<dt>CURLINFO_PRIMARY_IP</dt> 
<dd>Introduced in 7.19.0.</dd> 
<dt>CURLINFO_PRIMARY_PORT</dt> 
<dd>Introduced in 7.21.0.</dd> 
<dt>CURLINFO_PRIVATE</dt> 
<dd>Introduced in 7.10.3.</dd> 
<dt>CURLINFO_PROTOCOL</dt> 
<dd>Introduced in 7.52.0. Deprecated since 7.85.0.</dd> 
<dt>CURLINFO_PROXY_ERROR</dt> 
<dd>Introduced in 7.73.0.</dd> 
<dt>CURLINFO_PROXY_SSL_VERIFYRESULT</dt> 
<dd>Introduced in 7.52.0.</dd> 
<dt>CURLINFO_PROXYAUTH_AVAIL</dt> 
<dd>Introduced in 7.10.8.</dd> 
<dt>CURLINFO_PROXYAUTH_USED</dt> 
<dd>Introduced in 8.12.0.</dd> 
<dt>CURLINFO_PTR</dt> 
<dd>Introduced in 7.54.1.</dd> 
<dt>CURLINFO_QUEUE_TIME_T</dt> 
<dd>Introduced in 8.6.0.</dd> 
<dt>CURLINFO_REDIRECT_COUNT</dt> 
<dd>Introduced in 7.9.7.</dd> 
<dt>CURLINFO_REDIRECT_TIME</dt> 
<dd>Introduced in 7.9.7.</dd> 
<dt>CURLINFO_REDIRECT_TIME_T</dt> 
<dd>Introduced in 7.61.0.</dd> 
<dt>CURLINFO_REDIRECT_URL</dt> 
<dd>Introduced in 7.18.2.</dd> 
<dt>CURLINFO_REFERER</dt> 
<dd>Introduced in 7.76.0.</dd> 
<dt>CURLINFO_REQUEST_SIZE</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_RESPONSE_CODE</dt> 
<dd>Introduced in 7.10.8.</dd> 
<dt>CURLINFO_RETRY_AFTER</dt> 
<dd>Introduced in 7.66.0.</dd> 
<dt>CURLINFO_RTSP_CLIENT_CSEQ</dt> 
<dd>Introduced in 7.20.0.</dd> 
<dt>CURLINFO_RTSP_CSEQ_RECV</dt> 
<dd>Introduced in 7.20.0.</dd> 
<dt>CURLINFO_RTSP_SERVER_CSEQ</dt> 
<dd>Introduced in 7.20.0.</dd> 
<dt>CURLINFO_RTSP_SESSION_ID</dt> 
<dd>Introduced in 7.20.0.</dd> 
<dt>CURLINFO_SCHEME</dt> 
<dd>Introduced in 7.52.0.</dd> 
<dt>CURLINFO_SIZE_DELIVERED</dt> 
<dd>Introduced in 8.20.0.</dd> 
<dt>CURLINFO_SIZE_DOWNLOAD</dt> 
<dd>Introduced in 7.4.1. Deprecated since 7.55.0.</dd> 
<dt>CURLINFO_SIZE_DOWNLOAD_T</dt> 
<dd>Introduced in 7.55.0.</dd> 
<dt>CURLINFO_SIZE_UPLOAD</dt> 
<dd>Introduced in 7.4.1. Deprecated since 7.55.0.</dd> 
<dt>CURLINFO_SIZE_UPLOAD_T</dt> 
<dd>Introduced in 7.55.0.</dd> 
<dt>CURLINFO_SLIST</dt> 
<dd>Introduced in 7.12.3.</dd> 
<dt>CURLINFO_SOCKET</dt> 
<dd>Introduced in 7.45.0.</dd> 
<dt>CURLINFO_SPEED_DOWNLOAD</dt> 
<dd>Introduced in 7.4.1. Deprecated since 7.55.0.</dd> 
<dt>CURLINFO_SPEED_DOWNLOAD_T</dt> 
<dd>Introduced in 7.55.0.</dd> 
<dt>CURLINFO_SPEED_UPLOAD</dt> 
<dd>Introduced in 7.4.1. Deprecated since 7.55.0.</dd> 
<dt>CURLINFO_SPEED_UPLOAD_T</dt> 
<dd>Introduced in 7.55.0.</dd> 
<dt>CURLINFO_SSL_DATA_IN</dt> 
<dd>Introduced in 7.12.1. See <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</dd> 
<dt>CURLINFO_SSL_DATA_OUT</dt> 
<dd>Introduced in 7.12.1. See <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</dd> 
<dt>CURLINFO_SSL_ENGINES</dt> 
<dd>Introduced in 7.12.3.</dd> 
<dt>CURLINFO_SSL_VERIFYRESULT</dt> 
<dd>Introduced in 7.5.</dd> 
<dt>CURLINFO_STARTTRANSFER_TIME</dt> 
<dd>Introduced in 7.9.2.</dd> 
<dt>CURLINFO_STARTTRANSFER_TIME_T</dt> 
<dd>Introduced in 7.61.0.</dd> 
<dt>CURLINFO_STRING</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_TEXT</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</dd> 
<dt>CURLINFO_TLS_SESSION</dt> 
<dd>Introduced in 7.34.0. Deprecated since 7.48.0.</dd> 
<dt>CURLINFO_TLS_SSL_PTR</dt> 
<dd>Introduced in 7.48.0.</dd> 
<dt>CURLINFO_TOTAL_TIME</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_TOTAL_TIME_T</dt> 
<dd>Introduced in 7.61.0.</dd> 
<dt>CURLINFO_TYPEMASK</dt> 
<dd>Introduced in 7.4.1.</dd> 
<dt>CURLINFO_USED_PROXY</dt> 
<dd>Introduced in 8.7.0.</dd> 
<dt>CURLINFO_XFER_ID</dt> 
<dd>Introduced in 8.2.0.</dd> 
<dt>CURLIOCMD_NOP</dt> 
<dd>Introduced in 7.12.3. See <i><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a>(3)</i>.</dd> 
<dt>CURLIOCMD_RESTARTREAD</dt> 
<dd>Introduced in 7.12.3. See <i><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a>(3)</i>.</dd> 
<dt>CURLIOE_FAILRESTART</dt> 
<dd>Introduced in 7.12.3. See <i><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a>(3)</i>.</dd> 
<dt>CURLIOE_OK</dt> 
<dd>Introduced in 7.12.3. See <i><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a>(3)</i>.</dd> 
<dt>CURLIOE_UNKNOWNCMD</dt> 
<dd>Introduced in 7.12.3. See <i><a href="/docs/linux/man/3-curlopt_ioctlfunction/">CURLOPT_IOCTLFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHMATCH_MISMATCH</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHMATCH_MISSING</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHMATCH_OK</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHSTAT_DEFER</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHSTAT_FINE</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHSTAT_FINE_ADD_TO_FILE</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHSTAT_FINE_REPLACE</dt> 
<dd>Introduced in 7.73.0. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHSTAT_REJECT</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHTYPE_DSS</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHTYPE_ECDSA</dt> 
<dd>Introduced in 7.58.0. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHTYPE_ED25519</dt> 
<dd>Introduced in 7.58.0. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHTYPE_RSA</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHTYPE_RSA1</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLKHTYPE_UNKNOWN</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLM_ABORTED_BY_CALLBACK</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_ADDED_ALREADY</dt> 
<dd>Introduced in 7.33.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_BAD_EASY_HANDLE</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_BAD_FUNCTION_ARGUMENT</dt> 
<dd>Introduced in 7.69.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_BAD_HANDLE</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_BAD_SOCKET</dt> 
<dd>Introduced in 7.15.4. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_CALL_MULTI_PERFORM</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_CALL_MULTI_SOCKET</dt> 
<dd>Introduced in 7.15.5. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_INTERNAL_ERROR</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_OK</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_OUT_OF_MEMORY</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_RECURSIVE_API_CALL</dt> 
<dd>Introduced in 7.59.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_UNKNOWN_OPTION</dt> 
<dd>Introduced in 7.15.4. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_UNRECOVERABLE_POLL</dt> 
<dd>Introduced in 7.84.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLM_WAKEUP_FAILURE</dt> 
<dd>Introduced in 7.68.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLMIMEOPT_FORMESCAPE</dt> 
<dd>Introduced in 7.81.0. See <i>CURLOPT_MIME_OPTIONS(3)</i>.</dd> 
<dt>CURLMINFO_NONE</dt> 
<dd>Introduced in 8.16.0.</dd> 
<dt>CURLMINFO_XFERS_ADDED</dt> 
<dd>Introduced in 8.16.0.</dd> 
<dt>CURLMINFO_XFERS_CURRENT</dt> 
<dd>Introduced in 8.16.0.</dd> 
<dt>CURLMINFO_XFERS_DONE</dt> 
<dd>Introduced in 8.16.0.</dd> 
<dt>CURLMINFO_XFERS_PENDING</dt> 
<dd>Introduced in 8.16.0.</dd> 
<dt>CURLMINFO_XFERS_RUNNING</dt> 
<dd>Introduced in 8.16.0.</dd> 
<dt>CURLMNOTIFY_EASY_DONE</dt> 
<dd>Introduced in 8.17.0.</dd> 
<dt>CURLMNOTIFY_INFO_READ</dt> 
<dd>Introduced in 8.17.0.</dd> 
<dt>CURLMNWC_CLEAR_ALL</dt> 
<dd>Introduced in 8.20.0.</dd> 
<dt>CURLMNWC_CLEAR_CONNS</dt> 
<dd>Introduced in 8.16.0.</dd> 
<dt>CURLMNWC_CLEAR_DNS</dt> 
<dd>Introduced in 8.16.0.</dd> 
<dt>CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE</dt> 
<dd>Introduced in 7.30.0. See <i><a href="/docs/linux/man/3-curlmopt_chunk_length_penalty_size/">CURLMOPT_CHUNK_LENGTH_PENALTY_SIZE</a>(3)</i>.</dd> 
<dt>CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE</dt> 
<dd>Introduced in 7.30.0. See <i><a href="/docs/linux/man/3-curlmopt_content_length_penalty_size/">CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE</a>(3)</i>.</dd> 
<dt>CURLMOPT_MAX_CONCURRENT_STREAMS</dt> 
<dd>Introduced in 7.67.0. See <i>CURLMOPT_MAX_CONCURRENT_STREAMS(3)</i>.</dd> 
<dt>CURLMOPT_MAX_HOST_CONNECTIONS</dt> 
<dd>Introduced in 7.30.0. See <i><a href="/docs/linux/man/3-curlmopt_max_host_connections/">CURLMOPT_MAX_HOST_CONNECTIONS</a>(3)</i>.</dd> 
<dt>CURLMOPT_MAX_PIPELINE_LENGTH</dt> 
<dd>Introduced in 7.30.0. See <i><a href="/docs/linux/man/3-curlmopt_max_pipeline_length/">CURLMOPT_MAX_PIPELINE_LENGTH</a>(3)</i>.</dd> 
<dt>CURLMOPT_MAX_TOTAL_CONNECTIONS</dt> 
<dd>Introduced in 7.30.0. See <i><a href="/docs/linux/man/3-curlmopt_max_total_connections/">CURLMOPT_MAX_TOTAL_CONNECTIONS</a>(3)</i>.</dd> 
<dt>CURLMOPT_MAXCONNECTS</dt> 
<dd>Introduced in 7.16.3. See <i><a href="/docs/linux/man/3-curlmopt_maxconnects/">CURLMOPT_MAXCONNECTS</a>(3)</i>.</dd> 
<dt>CURLMOPT_NETWORK_CHANGED</dt> 
<dd>Introduced in 8.16.0. See <i>CURLMOPT_NETWORK_CHANGED(3)</i>.</dd> 
<dt>CURLMOPT_NOTIFYDATA</dt> 
<dd>Introduced in 8.17.0. See <i>CURLMOPT_NOTIFYDATA(3)</i>.</dd> 
<dt>CURLMOPT_NOTIFYFUNCTION</dt> 
<dd>Introduced in 8.17.0. See <i>CURLMOPT_NOTIFYFUNCTION(3)</i>.</dd> 
<dt>CURLMOPT_PIPELINING</dt> 
<dd>Introduced in 7.16.0. See <i><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a>(3)</i>.</dd> 
<dt>CURLMOPT_PIPELINING_SERVER_BL</dt> 
<dd>Introduced in 7.30.0. See <i><a href="/docs/linux/man/3-curlmopt_pipelining_server_bl/">CURLMOPT_PIPELINING_SERVER_BL</a>(3)</i>.</dd> 
<dt>CURLMOPT_PIPELINING_SITE_BL</dt> 
<dd>Introduced in 7.30.0. See <i><a href="/docs/linux/man/3-curlmopt_pipelining_site_bl/">CURLMOPT_PIPELINING_SITE_BL</a>(3)</i>.</dd> 
<dt>CURLMOPT_PUSHDATA</dt> 
<dd>Introduced in 7.44.0. See <i>CURLMOPT_PUSHDATA(3)</i>.</dd> 
<dt>CURLMOPT_PUSHFUNCTION</dt> 
<dd>Introduced in 7.44.0. See <i>CURLMOPT_PUSHFUNCTION(3)</i>.</dd> 
<dt>CURLMOPT_QUICK_EXIT</dt> 
<dd>Introduced in 8.20.0. See <i>CURLMOPT_QUICK_EXIT(3)</i>.</dd> 
<dt>CURLMOPT_RESOLVE_THREADS_MAX</dt> 
<dd>Introduced in 8.20.0. See <i>CURLMOPT_RESOLVE_THREADS_MAX(3)</i>.</dd> 
<dt>CURLMOPT_SOCKETDATA</dt> 
<dd>Introduced in 7.15.4. See <i><a href="/docs/linux/man/3-curlmopt_socketdata/">CURLMOPT_SOCKETDATA</a>(3)</i>.</dd> 
<dt>CURLMOPT_SOCKETFUNCTION</dt> 
<dd>Introduced in 7.15.4. See <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i>.</dd> 
<dt>CURLMOPT_TIMERDATA</dt> 
<dd>Introduced in 7.16.0. See <i><a href="/docs/linux/man/3-curlmopt_timerdata/">CURLMOPT_TIMERDATA</a>(3)</i>.</dd> 
<dt>CURLMOPT_TIMERFUNCTION</dt> 
<dd>Introduced in 7.16.0. See <i><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a>(3)</i>.</dd> 
<dt>CURLMSG_DONE</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a>(3)</i>.</dd> 
<dt>CURLMSG_NONE</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a>(3)</i>.</dd> 
<dt>CURLOPT</dt> 
<dd>Introduced in 7.69.0.</dd> 
<dt>CURLOPT_ABSTRACT_UNIX_SOCKET</dt> 
<dd>Introduced in 7.53.0. See <i>CURLOPT_ABSTRACT_UNIX_SOCKET(3)</i>.</dd> 
<dt>CURLOPT_ACCEPT_ENCODING</dt> 
<dd>Introduced in 7.21.6. See <i><a href="/docs/linux/man/3-curlopt_accept_encoding/">CURLOPT_ACCEPT_ENCODING</a>(3)</i>.</dd> 
<dt>CURLOPT_ACCEPTTIMEOUT_MS</dt> 
<dd>Introduced in 7.24.0. See <i><a href="/docs/linux/man/3-curlopt_accepttimeout_ms/">CURLOPT_ACCEPTTIMEOUT_MS</a>(3)</i>.</dd> 
<dt>CURLOPT_ADDRESS_SCOPE</dt> 
<dd>Introduced in 7.19.0. See <i><a href="/docs/linux/man/3-curlopt_address_scope/">CURLOPT_ADDRESS_SCOPE</a>(3)</i>.</dd> 
<dt>CURLOPT_ALTSVC</dt> 
<dd>Introduced in 7.64.1. See <i>CURLOPT_ALTSVC(3)</i>.</dd> 
<dt>CURLOPT_ALTSVC_CTRL</dt> 
<dd>Introduced in 7.64.1. See <i>CURLOPT_ALTSVC_CTRL(3)</i>.</dd> 
<dt>CURLOPT_APPEND</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-curlopt_append/">CURLOPT_APPEND</a>(3)</i>.</dd> 
<dt>CURLOPT_AUTOREFERER</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_autoreferer/">CURLOPT_AUTOREFERER</a>(3)</i>.</dd> 
<dt>CURLOPT_AWS_SIGV4</dt> 
<dd>Introduced in 7.75.0. See <i>CURLOPT_AWS_SIGV4(3)</i>.</dd> 
<dt>CURLOPT_BUFFERSIZE</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curlopt_buffersize/">CURLOPT_BUFFERSIZE</a>(3)</i>.</dd> 
<dt>CURLOPT_CA_CACHE_TIMEOUT</dt> 
<dd>Introduced in 7.87.0. See <i>CURLOPT_CA_CACHE_TIMEOUT(3)</i>.</dd> 
<dt>CURLOPT_CAINFO</dt> 
<dd>Introduced in 7.4.2. See <i><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a>(3)</i>.</dd> 
<dt>CURLOPT_CAINFO_BLOB</dt> 
<dd>Introduced in 7.77.0. See <i>CURLOPT_CAINFO_BLOB(3)</i>.</dd> 
<dt>CURLOPT_CAPATH</dt> 
<dd>Introduced in 7.9.8. See <i><a href="/docs/linux/man/3-curlopt_capath/">CURLOPT_CAPATH</a>(3)</i>.</dd> 
<dt>CURLOPT_CERTINFO</dt> 
<dd>Introduced in 7.19.1. See <i><a href="/docs/linux/man/3-curlopt_certinfo/">CURLOPT_CERTINFO</a>(3)</i>.</dd> 
<dt>CURLOPT_CHUNK_BGN_FUNCTION</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_bgn_function/">CURLOPT_CHUNK_BGN_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_CHUNK_DATA</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_data/">CURLOPT_CHUNK_DATA</a>(3)</i>.</dd> 
<dt>CURLOPT_CHUNK_END_FUNCTION</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_chunk_end_function/">CURLOPT_CHUNK_END_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_CLOSEFUNCTION</dt> 
<dd>Introduced in 7.7. Deprecated since 7.11.1.</dd> 
<dt>CURLOPT_CLOSEPOLICY</dt> 
<dd>Introduced in 7.7. Deprecated since 7.16.1.</dd> 
<dt>CURLOPT_CLOSESOCKETDATA</dt> 
<dd>Introduced in 7.21.7. See <i><a href="/docs/linux/man/3-curlopt_closesocketdata/">CURLOPT_CLOSESOCKETDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_CLOSESOCKETFUNCTION</dt> 
<dd>Introduced in 7.21.7. See <i><a href="/docs/linux/man/3-curlopt_closesocketfunction/">CURLOPT_CLOSESOCKETFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_CONNECT_ONLY</dt> 
<dd>Introduced in 7.15.2. See <i><a href="/docs/linux/man/3-curlopt_connect_only/">CURLOPT_CONNECT_ONLY</a>(3)</i>.</dd> 
<dt>CURLOPT_CONNECT_TO</dt> 
<dd>Introduced in 7.49.0. See <i>CURLOPT_CONNECT_TO(3)</i>.</dd> 
<dt>CURLOPT_CONNECTTIMEOUT</dt> 
<dd>Introduced in 7.7. See <i><a href="/docs/linux/man/3-curlopt_connecttimeout/">CURLOPT_CONNECTTIMEOUT</a>(3)</i>.</dd> 
<dt>CURLOPT_CONNECTTIMEOUT_MS</dt> 
<dd>Introduced in 7.16.2. See <i><a href="/docs/linux/man/3-curlopt_connecttimeout_ms/">CURLOPT_CONNECTTIMEOUT_MS</a>(3)</i>.</dd> 
<dt>CURLOPT_CONV_FROM_NETWORK_FUNCTION</dt> 
<dd>Introduced in 7.15.4. Deprecated since 7.82.0.</dd> 
<dt>CURLOPT_CONV_FROM_UTF8_FUNCTION</dt> 
<dd>Introduced in 7.15.4. Deprecated since 7.82.0.</dd> 
<dt>CURLOPT_CONV_TO_NETWORK_FUNCTION</dt> 
<dd>Introduced in 7.15.4. Deprecated since 7.82.0.</dd> 
<dt>CURLOPT_COOKIE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a>(3)</i>.</dd> 
<dt>CURLOPT_COOKIEFILE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a>(3)</i>.</dd> 
<dt>CURLOPT_COOKIEJAR</dt> 
<dd>Introduced in 7.9. See <i><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a>(3)</i>.</dd> 
<dt>CURLOPT_COOKIELIST</dt> 
<dd>Introduced in 7.14.1. See <i><a href="/docs/linux/man/3-curlopt_cookielist/">CURLOPT_COOKIELIST</a>(3)</i>.</dd> 
<dt>CURLOPT_COOKIESESSION</dt> 
<dd>Introduced in 7.9.7. See <i><a href="/docs/linux/man/3-curlopt_cookiesession/">CURLOPT_COOKIESESSION</a>(3)</i>.</dd> 
<dt>CURLOPT_COPYPOSTFIELDS</dt> 
<dd>Introduced in 7.17.1. See <i><a href="/docs/linux/man/3-curlopt_copypostfields/">CURLOPT_COPYPOSTFIELDS</a>(3)</i>.</dd> 
<dt>CURLOPT_CRLF</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_crlf/">CURLOPT_CRLF</a>(3)</i>.</dd> 
<dt>CURLOPT_CRLFILE</dt> 
<dd>Introduced in 7.19.0. See <i><a href="/docs/linux/man/3-curlopt_crlfile/">CURLOPT_CRLFILE</a>(3)</i>.</dd> 
<dt>CURLOPT_CURLU</dt> 
<dd>Introduced in 7.63.0. See <i>CURLOPT_CURLU(3)</i>.</dd> 
<dt>CURLOPT_CUSTOMREQUEST</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a>(3)</i>.</dd> 
<dt>CURLOPT_DEBUGDATA</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-curlopt_debugdata/">CURLOPT_DEBUGDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_DEBUGFUNCTION</dt> 
<dd>Introduced in 7.9.6. See <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_DEFAULT_PROTOCOL</dt> 
<dd>Introduced in 7.45.0. See <i>CURLOPT_DEFAULT_PROTOCOL(3)</i>.</dd> 
<dt>CURLOPT_DIRLISTONLY</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-curlopt_dirlistonly/">CURLOPT_DIRLISTONLY</a>(3)</i>.</dd> 
<dt>CURLOPT_DISALLOW_USERNAME_IN_URL</dt> 
<dd>Introduced in 7.61.0. See <i>CURLOPT_DISALLOW_USERNAME_IN_URL(3)</i>.</dd> 
<dt>CURLOPT_DNS_CACHE_TIMEOUT</dt> 
<dd>Introduced in 7.9.3. See <i><a href="/docs/linux/man/3-curlopt_dns_cache_timeout/">CURLOPT_DNS_CACHE_TIMEOUT</a>(3)</i>.</dd> 
<dt>CURLOPT_DNS_INTERFACE</dt> 
<dd>Introduced in 7.33.0. See <i><a href="/docs/linux/man/3-curlopt_dns_interface/">CURLOPT_DNS_INTERFACE</a>(3)</i>.</dd> 
<dt>CURLOPT_DNS_LOCAL_IP4</dt> 
<dd>Introduced in 7.33.0. See <i><a href="/docs/linux/man/3-curlopt_dns_local_ip4/">CURLOPT_DNS_LOCAL_IP4</a>(3)</i>.</dd> 
<dt>CURLOPT_DNS_LOCAL_IP6</dt> 
<dd>Introduced in 7.33.0. See <i><a href="/docs/linux/man/3-curlopt_dns_local_ip6/">CURLOPT_DNS_LOCAL_IP6</a>(3)</i>.</dd> 
<dt>CURLOPT_DNS_SERVERS</dt> 
<dd>Introduced in 7.24.0. See <i><a href="/docs/linux/man/3-curlopt_dns_servers/">CURLOPT_DNS_SERVERS</a>(3)</i>.</dd> 
<dt>CURLOPT_DNS_SHUFFLE_ADDRESSES</dt> 
<dd>Introduced in 7.60.0. See <i>CURLOPT_DNS_SHUFFLE_ADDRESSES(3)</i>.</dd> 
<dt>CURLOPT_DNS_USE_GLOBAL_CACHE</dt> 
<dd>Introduced in 7.9.3. Deprecated since 7.11.1.</dd> 
<dt>CURLOPT_DOH_SSL_VERIFYHOST</dt> 
<dd>Introduced in 7.76.0. See <i>CURLOPT_DOH_SSL_VERIFYHOST(3)</i>.</dd> 
<dt>CURLOPT_DOH_SSL_VERIFYPEER</dt> 
<dd>Introduced in 7.76.0. See <i>CURLOPT_DOH_SSL_VERIFYPEER(3)</i>.</dd> 
<dt>CURLOPT_DOH_SSL_VERIFYSTATUS</dt> 
<dd>Introduced in 7.76.0. See <i>CURLOPT_DOH_SSL_VERIFYSTATUS(3)</i>.</dd> 
<dt>CURLOPT_DOH_URL</dt> 
<dd>Introduced in 7.62.0. See <i>CURLOPT_DOH_URL(3)</i>.</dd> 
<dt>CURLOPT_ECH</dt> 
<dd>Introduced in 8.8.0. See <i>CURLOPT_ECH(3)</i>.</dd> 
<dt>CURLOPT_EGDSOCKET</dt> 
<dd>Introduced in 7.7. Deprecated since 7.84.0.</dd> 
<dt>CURLOPT_ENCODING</dt> 
<dd>Introduced in 7.10. Deprecated since 7.21.6.</dd> 
<dt>CURLOPT_ERRORBUFFER</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i>.</dd> 
<dt>CURLOPT_EXPECT_100_TIMEOUT_MS</dt> 
<dd>Introduced in 7.36.0. See <i><a href="/docs/linux/man/3-curlopt_expect_100_timeout_ms/">CURLOPT_EXPECT_100_TIMEOUT_MS</a>(3)</i>.</dd> 
<dt>CURLOPT_FAILONERROR</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_failonerror/">CURLOPT_FAILONERROR</a>(3)</i>.</dd> 
<dt>CURLOPT_FILE</dt> 
<dd>Introduced in 7.1. Deprecated since 7.9.7.</dd> 
<dt>CURLOPT_FILETIME</dt> 
<dd>Introduced in 7.5. See <i><a href="/docs/linux/man/3-curlopt_filetime/">CURLOPT_FILETIME</a>(3)</i>.</dd> 
<dt>CURLOPT_FNMATCH_DATA</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_fnmatch_data/">CURLOPT_FNMATCH_DATA</a>(3)</i>.</dd> 
<dt>CURLOPT_FNMATCH_FUNCTION</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_fnmatch_function/">CURLOPT_FNMATCH_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_FOLLOWLOCATION</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>.</dd> 
<dt>CURLOPT_FORBID_REUSE</dt> 
<dd>Introduced in 7.7. See <i><a href="/docs/linux/man/3-curlopt_forbid_reuse/">CURLOPT_FORBID_REUSE</a>(3)</i>.</dd> 
<dt>CURLOPT_FRESH_CONNECT</dt> 
<dd>Introduced in 7.7. See <i><a href="/docs/linux/man/3-curlopt_fresh_connect/">CURLOPT_FRESH_CONNECT</a>(3)</i>.</dd> 
<dt>CURLOPT_FTP_ACCOUNT</dt> 
<dd>Introduced in 7.13.0. See <i><a href="/docs/linux/man/3-curlopt_ftp_account/">CURLOPT_FTP_ACCOUNT</a>(3)</i>.</dd> 
<dt>CURLOPT_FTP_ALTERNATIVE_TO_USER</dt> 
<dd>Introduced in 7.15.5. See <i><a href="/docs/linux/man/3-curlopt_ftp_alternative_to_user/">CURLOPT_FTP_ALTERNATIVE_TO_USER</a>(3)</i>.</dd> 
<dt>CURLOPT_FTP_CREATE_MISSING_DIRS</dt> 
<dd>Introduced in 7.10.7. See <i><a href="/docs/linux/man/3-curlopt_ftp_create_missing_dirs/">CURLOPT_FTP_CREATE_MISSING_DIRS</a>(3)</i>.</dd> 
<dt>CURLOPT_FTP_FILEMETHOD</dt> 
<dd>Introduced in 7.15.1. See <i><a href="/docs/linux/man/3-curlopt_ftp_filemethod/">CURLOPT_FTP_FILEMETHOD</a>(3)</i>.</dd> 
<dt>CURLOPT_FTP_RESPONSE_TIMEOUT</dt> 
<dd>Introduced in 7.10.8. Deprecated since 7.85.0.</dd> 
<dt>CURLOPT_FTP_SKIP_PASV_IP</dt> 
<dd>Introduced in 7.15.0. See <i><a href="/docs/linux/man/3-curlopt_ftp_skip_pasv_ip/">CURLOPT_FTP_SKIP_PASV_IP</a>(3)</i>.</dd> 
<dt>CURLOPT_FTP_SSL</dt> 
<dd>Introduced in 7.11.0. Deprecated since 7.16.4.</dd> 
<dt>CURLOPT_FTP_SSL_CCC</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ftp_ssl_ccc/">CURLOPT_FTP_SSL_CCC</a>(3)</i>.</dd> 
<dt>CURLOPT_FTP_USE_EPRT</dt> 
<dd>Introduced in 7.10.5. See <i><a href="/docs/linux/man/3-curlopt_ftp_use_eprt/">CURLOPT_FTP_USE_EPRT</a>(3)</i>.</dd> 
<dt>CURLOPT_FTP_USE_EPSV</dt> 
<dd>Introduced in 7.9.2. See <i><a href="/docs/linux/man/3-curlopt_ftp_use_epsv/">CURLOPT_FTP_USE_EPSV</a>(3)</i>.</dd> 
<dt>CURLOPT_FTP_USE_PRET</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_ftp_use_pret/">CURLOPT_FTP_USE_PRET</a>(3)</i>.</dd> 
<dt>CURLOPT_FTPAPPEND</dt> 
<dd>Introduced in 7.1. Deprecated since 7.16.4.</dd> 
<dt>CURLOPT_FTPASCII</dt> 
<dd>Introduced in 7.1. Deprecated since 7.11.1.</dd> 
<dt>CURLOPT_FTPLISTONLY</dt> 
<dd>Introduced in 7.1. Deprecated since 7.16.4.</dd> 
<dt>CURLOPT_FTPPORT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_ftpport/">CURLOPT_FTPPORT</a>(3)</i>.</dd> 
<dt>CURLOPT_FTPSSLAUTH</dt> 
<dd>Introduced in 7.12.2. See <i><a href="/docs/linux/man/3-curlopt_ftpsslauth/">CURLOPT_FTPSSLAUTH</a>(3)</i>.</dd> 
<dt>CURLOPT_GSSAPI_DELEGATION</dt> 
<dd>Introduced in 7.22.0. See <i><a href="/docs/linux/man/3-curlopt_gssapi_delegation/">CURLOPT_GSSAPI_DELEGATION</a>(3)</i>.</dd> 
<dt>CURLOPT_HAPPY_EYEBALLS_TIMEOUT_MS</dt> 
<dd>Introduced in 7.59.0. See <i>CURLOPT_HAPPY_EYEBALLS_TIMEOUT_MS(3)</i>.</dd> 
<dt>CURLOPT_HAPROXY_CLIENT_IP</dt> 
<dd>Introduced in 8.2.0. See <i>CURLOPT_HAPROXY_CLIENT_IP(3)</i>.</dd> 
<dt>CURLOPT_HAPROXYPROTOCOL</dt> 
<dd>Introduced in 7.60.0. See <i>CURLOPT_HAPROXYPROTOCOL(3)</i>.</dd> 
<dt>CURLOPT_HEADER</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_header/">CURLOPT_HEADER</a>(3)</i>.</dd> 
<dt>CURLOPT_HEADERDATA</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curlopt_headerdata/">CURLOPT_HEADERDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_HEADERFUNCTION</dt> 
<dd>Introduced in 7.7.2. See <i><a href="/docs/linux/man/3-curlopt_headerfunction/">CURLOPT_HEADERFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_HEADEROPT</dt> 
<dd>Introduced in 7.37.0. See <i><a href="/docs/linux/man/3-curlopt_headeropt/">CURLOPT_HEADEROPT</a>(3)</i>.</dd> 
<dt>CURLOPT_HSTS</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTS(3)</i>.</dd> 
<dt>CURLOPT_HSTS_CTRL</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTS_CTRL(3)</i>.</dd> 
<dt>CURLOPT_HSTSREADDATA</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTSREADDATA(3)</i>.</dd> 
<dt>CURLOPT_HSTSREADFUNCTION</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTSREADFUNCTION(3)</i>.</dd> 
<dt>CURLOPT_HSTSWRITEDATA</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTSWRITEDATA(3)</i>.</dd> 
<dt>CURLOPT_HSTSWRITEFUNCTION</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTSWRITEFUNCTION(3)</i>.</dd> 
<dt>CURLOPT_HTTP09_ALLOWED</dt> 
<dd>Introduced in 7.64.0. See <i>CURLOPT_HTTP09_ALLOWED(3)</i>.</dd> 
<dt>CURLOPT_HTTP200ALIASES</dt> 
<dd>Introduced in 7.10.3. See <i><a href="/docs/linux/man/3-curlopt_http200aliases/">CURLOPT_HTTP200ALIASES</a>(3)</i>.</dd> 
<dt>CURLOPT_HTTP_CONTENT_DECODING</dt> 
<dd>Introduced in 7.16.2. See <i><a href="/docs/linux/man/3-curlopt_http_content_decoding/">CURLOPT_HTTP_CONTENT_DECODING</a>(3)</i>.</dd> 
<dt>CURLOPT_HTTP_TRANSFER_DECODING</dt> 
<dd>Introduced in 7.16.2. See <i><a href="/docs/linux/man/3-curlopt_http_transfer_decoding/">CURLOPT_HTTP_TRANSFER_DECODING</a>(3)</i>.</dd> 
<dt>CURLOPT_HTTP_VERSION</dt> 
<dd>Introduced in 7.9.1. See <i><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a>(3)</i>.</dd> 
<dt>CURLOPT_HTTPAUTH</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i>.</dd> 
<dt>CURLOPT_HTTPGET</dt> 
<dd>Introduced in 7.8.1. See <i><a href="/docs/linux/man/3-curlopt_httpget/">CURLOPT_HTTPGET</a>(3)</i>.</dd> 
<dt>CURLOPT_HTTPHEADER</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_httpheader/">CURLOPT_HTTPHEADER</a>(3)</i>.</dd> 
<dt>CURLOPT_HTTPPOST</dt> 
<dd>Introduced in 7.1. Deprecated since 7.56.0.</dd> 
<dt>CURLOPT_HTTPPROXYTUNNEL</dt> 
<dd>Introduced in 7.3. See <i><a href="/docs/linux/man/3-curlopt_httpproxytunnel/">CURLOPT_HTTPPROXYTUNNEL</a>(3)</i>.</dd> 
<dt>CURLOPT_HTTPREQUEST</dt> 
<dd>Introduced in 7.1. Last used in 7.15.5.</dd> 
<dt>CURLOPT_IGNORE_CONTENT_LENGTH</dt> 
<dd>Introduced in 7.14.1. See <i><a href="/docs/linux/man/3-curlopt_ignore_content_length/">CURLOPT_IGNORE_CONTENT_LENGTH</a>(3)</i>.</dd> 
<dt>CURLOPT_INFILE</dt> 
<dd>Introduced in 7.1. Deprecated since 7.9.7.</dd> 
<dt>CURLOPT_INFILESIZE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_infilesize/">CURLOPT_INFILESIZE</a>(3)</i>.</dd> 
<dt>CURLOPT_INFILESIZE_LARGE</dt> 
<dd>Introduced in 7.11.0. See <i><a href="/docs/linux/man/3-curlopt_infilesize_large/">CURLOPT_INFILESIZE_LARGE</a>(3)</i>.</dd> 
<dt>CURLOPT_INTERFACE</dt> 
<dd>Introduced in 7.3. See <i><a href="/docs/linux/man/3-curlopt_interface/">CURLOPT_INTERFACE</a>(3)</i>.</dd> 
<dt>CURLOPT_INTERLEAVEDATA</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_interleavedata/">CURLOPT_INTERLEAVEDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_INTERLEAVEFUNCTION</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_interleavefunction/">CURLOPT_INTERLEAVEFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_IOCTLDATA</dt> 
<dd>Introduced in 7.12.3. Deprecated since 7.18.0.</dd> 
<dt>CURLOPT_IOCTLFUNCTION</dt> 
<dd>Introduced in 7.12.3. Deprecated since 7.18.0.</dd> 
<dt>CURLOPT_IPRESOLVE</dt> 
<dd>Introduced in 7.10.8. See <i><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a>(3)</i>.</dd> 
<dt>CURLOPT_ISSUERCERT</dt> 
<dd>Introduced in 7.19.0. See <i><a href="/docs/linux/man/3-curlopt_issuercert/">CURLOPT_ISSUERCERT</a>(3)</i>.</dd> 
<dt>CURLOPT_ISSUERCERT_BLOB</dt> 
<dd>Introduced in 7.71.0. See <i>CURLOPT_ISSUERCERT_BLOB(3)</i>.</dd> 
<dt>CURLOPT_KEEP_SENDING_ON_ERROR</dt> 
<dd>Introduced in 7.51.0. See <i>CURLOPT_KEEP_SENDING_ON_ERROR(3)</i>.</dd> 
<dt>CURLOPT_KEYPASSWD</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-curlopt_keypasswd/">CURLOPT_KEYPASSWD</a>(3)</i>.</dd> 
<dt>CURLOPT_KRB4LEVEL</dt> 
<dd>Introduced in 7.3. Deprecated since 7.17.0.</dd> 
<dt>CURLOPT_KRBLEVEL</dt> 
<dd>Introduced in 7.16.4. Deprecated since 8.17.0.</dd> 
<dt>CURLOPT_LOCALPORT</dt> 
<dd>Introduced in 7.15.2. See <i><a href="/docs/linux/man/3-curlopt_localport/">CURLOPT_LOCALPORT</a>(3)</i>.</dd> 
<dt>CURLOPT_LOCALPORTRANGE</dt> 
<dd>Introduced in 7.15.2. See <i><a href="/docs/linux/man/3-curlopt_localportrange/">CURLOPT_LOCALPORTRANGE</a>(3)</i>.</dd> 
<dt>CURLOPT_LOGIN_OPTIONS</dt> 
<dd>Introduced in 7.34.0. See <i><a href="/docs/linux/man/3-curlopt_login_options/">CURLOPT_LOGIN_OPTIONS</a>(3)</i>.</dd> 
<dt>CURLOPT_LOW_SPEED_LIMIT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_low_speed_limit/">CURLOPT_LOW_SPEED_LIMIT</a>(3)</i>.</dd> 
<dt>CURLOPT_LOW_SPEED_TIME</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_low_speed_time/">CURLOPT_LOW_SPEED_TIME</a>(3)</i>.</dd> 
<dt>CURLOPT_MAIL_AUTH</dt> 
<dd>Introduced in 7.25.0. See <i><a href="/docs/linux/man/3-curlopt_mail_auth/">CURLOPT_MAIL_AUTH</a>(3)</i>.</dd> 
<dt>CURLOPT_MAIL_FROM</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_mail_from/">CURLOPT_MAIL_FROM</a>(3)</i>.</dd> 
<dt>CURLOPT_MAIL_RCPT</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_mail_rcpt/">CURLOPT_MAIL_RCPT</a>(3)</i>.</dd> 
<dt>CURLOPT_MAIL_RCPT_ALLLOWFAILS</dt> 
<dd>Introduced in 7.69.0. Deprecated since 8.2.0.</dd> 
<dt>CURLOPT_MAIL_RCPT_ALLOWFAILS</dt> 
<dd>Introduced in 8.2.0. See <i>CURLOPT_MAIL_RCPT_ALLOWFAILS(3)</i>.</dd> 
<dt>CURLOPT_MAX_RECV_SPEED_LARGE</dt> 
<dd>Introduced in 7.15.5. See <i><a href="/docs/linux/man/3-curlopt_max_recv_speed_large/">CURLOPT_MAX_RECV_SPEED_LARGE</a>(3)</i>.</dd> 
<dt>CURLOPT_MAX_SEND_SPEED_LARGE</dt> 
<dd>Introduced in 7.15.5. See <i><a href="/docs/linux/man/3-curlopt_max_send_speed_large/">CURLOPT_MAX_SEND_SPEED_LARGE</a>(3)</i>.</dd> 
<dt>CURLOPT_MAXAGE_CONN</dt> 
<dd>Introduced in 7.65.0. See <i>CURLOPT_MAXAGE_CONN(3)</i>.</dd> 
<dt>CURLOPT_MAXCONNECTS</dt> 
<dd>Introduced in 7.7. See <i><a href="/docs/linux/man/3-curlopt_maxconnects/">CURLOPT_MAXCONNECTS</a>(3)</i>.</dd> 
<dt>CURLOPT_MAXFILESIZE</dt> 
<dd>Introduced in 7.10.8. See <i><a href="/docs/linux/man/3-curlopt_maxfilesize/">CURLOPT_MAXFILESIZE</a>(3)</i>.</dd> 
<dt>CURLOPT_MAXFILESIZE_LARGE</dt> 
<dd>Introduced in 7.11.0. See <i><a href="/docs/linux/man/3-curlopt_maxfilesize_large/">CURLOPT_MAXFILESIZE_LARGE</a>(3)</i>.</dd> 
<dt>CURLOPT_MAXLIFETIME_CONN</dt> 
<dd>Introduced in 7.80.0. See <i>CURLOPT_MAXLIFETIME_CONN(3)</i>.</dd> 
<dt>CURLOPT_MAXREDIRS</dt> 
<dd>Introduced in 7.5. See <i><a href="/docs/linux/man/3-curlopt_maxredirs/">CURLOPT_MAXREDIRS</a>(3)</i>.</dd> 
<dt>CURLOPT_MIME_OPTIONS</dt> 
<dd>Introduced in 7.81.0. See <i>CURLOPT_MIME_OPTIONS(3)</i>.</dd> 
<dt>CURLOPT_MIMEPOST</dt> 
<dd>Introduced in 7.56.0. See <i>CURLOPT_MIMEPOST(3)</i>.</dd> 
<dt>CURLOPT_MUTE</dt> 
<dd>Introduced in 7.1. Deprecated since 7.8.</dd> 
<dt>CURLOPT_NETRC</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_netrc/">CURLOPT_NETRC</a>(3)</i>.</dd> 
<dt>CURLOPT_NETRC_FILE</dt> 
<dd>Introduced in 7.11.0. See <i><a href="/docs/linux/man/3-curlopt_netrc_file/">CURLOPT_NETRC_FILE</a>(3)</i>.</dd> 
<dt>CURLOPT_NEW_DIRECTORY_PERMS</dt> 
<dd>Introduced in 7.16.4. See <i><a href="/docs/linux/man/3-curlopt_new_directory_perms/">CURLOPT_NEW_DIRECTORY_PERMS</a>(3)</i>.</dd> 
<dt>CURLOPT_NEW_FILE_PERMS</dt> 
<dd>Introduced in 7.16.4. See <i><a href="/docs/linux/man/3-curlopt_new_file_perms/">CURLOPT_NEW_FILE_PERMS</a>(3)</i>.</dd> 
<dt>CURLOPT_NOBODY</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a>(3)</i>.</dd> 
<dt>CURLOPT_NOPROGRESS</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_noprogress/">CURLOPT_NOPROGRESS</a>(3)</i>.</dd> 
<dt>CURLOPT_NOPROXY</dt> 
<dd>Introduced in 7.19.4. See <i><a href="/docs/linux/man/3-curlopt_noproxy/">CURLOPT_NOPROXY</a>(3)</i>.</dd> 
<dt>CURLOPT_NOSIGNAL</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curlopt_nosignal/">CURLOPT_NOSIGNAL</a>(3)</i>.</dd> 
<dt>CURLOPT_NOTHING</dt> 
<dd>Introduced in 7.1.1. Deprecated since 7.11.1.</dd> 
<dt>CURLOPT_OPENSOCKETDATA</dt> 
<dd>Introduced in 7.17.1. See <i><a href="/docs/linux/man/3-curlopt_opensocketdata/">CURLOPT_OPENSOCKETDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_OPENSOCKETFUNCTION</dt> 
<dd>Introduced in 7.17.1. See <i><a href="/docs/linux/man/3-curlopt_opensocketfunction/">CURLOPT_OPENSOCKETFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_PASSWDDATA</dt> 
<dd>Introduced in 7.4.2. Deprecated since 7.11.1.</dd> 
<dt>CURLOPT_PASSWDFUNCTION</dt> 
<dd>Introduced in 7.4.2. Deprecated since 7.11.1.</dd> 
<dt>CURLOPT_PASSWORD</dt> 
<dd>Introduced in 7.19.1. See <i><a href="/docs/linux/man/3-curlopt_password/">CURLOPT_PASSWORD</a>(3)</i>.</dd> 
<dt>CURLOPT_PASV_HOST</dt> 
<dd>Introduced in 7.12.1. Deprecated since 7.16.0.</dd> 
<dt>CURLOPT_PATH_AS_IS</dt> 
<dd>Introduced in 7.42.0. See <i>CURLOPT_PATH_AS_IS(3)</i>.</dd> 
<dt>CURLOPT_PINNEDPUBLICKEY</dt> 
<dd>Introduced in 7.39.0. See <i><a href="/docs/linux/man/3-curlopt_pinnedpublickey/">CURLOPT_PINNEDPUBLICKEY</a>(3)</i>.</dd> 
<dt>CURLOPT_PIPEWAIT</dt> 
<dd>Introduced in 7.43.0. See <i>CURLOPT_PIPEWAIT(3)</i>.</dd> 
<dt>CURLOPT_PORT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_port/">CURLOPT_PORT</a>(3)</i>.</dd> 
<dt>CURLOPT_POST</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a>(3)</i>.</dd> 
<dt>CURLOPT_POST301</dt> 
<dd>Introduced in 7.17.1. Deprecated since 7.19.1.</dd> 
<dt>CURLOPT_POSTFIELDS</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a>(3)</i>.</dd> 
<dt>CURLOPT_POSTFIELDSIZE</dt> 
<dd>Introduced in 7.2. See <i><a href="/docs/linux/man/3-curlopt_postfieldsize/">CURLOPT_POSTFIELDSIZE</a>(3)</i>.</dd> 
<dt>CURLOPT_POSTFIELDSIZE_LARGE</dt> 
<dd>Introduced in 7.11.1. See <i><a href="/docs/linux/man/3-curlopt_postfieldsize_large/">CURLOPT_POSTFIELDSIZE_LARGE</a>(3)</i>.</dd> 
<dt>CURLOPT_POSTQUOTE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_postquote/">CURLOPT_POSTQUOTE</a>(3)</i>.</dd> 
<dt>CURLOPT_POSTREDIR</dt> 
<dd>Introduced in 7.19.1. See <i><a href="/docs/linux/man/3-curlopt_postredir/">CURLOPT_POSTREDIR</a>(3)</i>.</dd> 
<dt>CURLOPT_PRE_PROXY</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PRE_PROXY(3)</i>.</dd> 
<dt>CURLOPT_PREQUOTE</dt> 
<dd>Introduced in 7.9.5. See <i><a href="/docs/linux/man/3-curlopt_prequote/">CURLOPT_PREQUOTE</a>(3)</i>.</dd> 
<dt>CURLOPT_PREREQDATA</dt> 
<dd>Introduced in 7.80.0. See <i>CURLOPT_PREREQDATA(3)</i>.</dd> 
<dt>CURLOPT_PREREQFUNCTION</dt> 
<dd>Introduced in 7.80.0. See <i>CURLOPT_PREREQFUNCTION(3)</i>.</dd> 
<dt>CURLOPT_PRIVATE</dt> 
<dd>Introduced in 7.10.3. See <i><a href="/docs/linux/man/3-curlopt_private/">CURLOPT_PRIVATE</a>(3)</i>.</dd> 
<dt>CURLOPT_PROGRESSDATA</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_progressdata/">CURLOPT_PROGRESSDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_PROGRESSFUNCTION</dt> 
<dd>Introduced in 7.1. Deprecated since 7.32.0.</dd> 
<dt>CURLOPT_PROTOCOLS</dt> 
<dd>Introduced in 7.19.4. Deprecated since 7.85.0.</dd> 
<dt>CURLOPT_PROTOCOLS_STR</dt> 
<dd>Introduced in 7.85.0. See <i>CURLOPT_PROTOCOLS_STR(3)</i>.</dd> 
<dt>CURLOPT_PROXY</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a>(3)</i>.</dd> 
<dt>CURLOPT_PROXY_CAINFO</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_CAINFO(3)</i>.</dd> 
<dt>CURLOPT_PROXY_CAINFO_BLOB</dt> 
<dd>Introduced in 7.77.0. See <i>CURLOPT_PROXY_CAINFO_BLOB(3)</i>.</dd> 
<dt>CURLOPT_PROXY_CAPATH</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_CAPATH(3)</i>.</dd> 
<dt>CURLOPT_PROXY_CRLFILE</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_CRLFILE(3)</i>.</dd> 
<dt>CURLOPT_PROXY_ISSUERCERT</dt> 
<dd>Introduced in 7.71.0. See <i>CURLOPT_PROXY_ISSUERCERT(3)</i>.</dd> 
<dt>CURLOPT_PROXY_ISSUERCERT_BLOB</dt> 
<dd>Introduced in 7.71.0. See <i>CURLOPT_PROXY_ISSUERCERT_BLOB(3)</i>.</dd> 
<dt>CURLOPT_PROXY_KEYPASSWD</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_KEYPASSWD(3)</i>.</dd> 
<dt>CURLOPT_PROXY_PINNEDPUBLICKEY</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_PINNEDPUBLICKEY(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SERVICE_NAME</dt> 
<dd>Introduced in 7.43.0. See <i>CURLOPT_PROXY_SERVICE_NAME(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSL_CIPHER_LIST</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_SSL_CIPHER_LIST(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSL_OPTIONS</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_SSL_OPTIONS(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSL_VERIFYHOST</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_SSL_VERIFYHOST(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSL_VERIFYPEER</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_SSL_VERIFYPEER(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSLCERT</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_SSLCERT(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSLCERT_BLOB</dt> 
<dd>Introduced in 7.71.0. See <i>CURLOPT_PROXY_SSLCERT_BLOB(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSLCERTTYPE</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_SSLCERTTYPE(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSLKEY</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_SSLKEY(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSLKEY_BLOB</dt> 
<dd>Introduced in 7.71.0. See <i>CURLOPT_PROXY_SSLKEY_BLOB(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSLKEYTYPE</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_SSLKEYTYPE(3)</i>.</dd> 
<dt>CURLOPT_PROXY_SSLVERSION</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_SSLVERSION(3)</i>.</dd> 
<dt>CURLOPT_PROXY_TLS13_CIPHERS</dt> 
<dd>Introduced in 7.61.0. See <i>CURLOPT_PROXY_TLS13_CIPHERS(3)</i>.</dd> 
<dt>CURLOPT_PROXY_TLSAUTH_PASSWORD</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_TLSAUTH_PASSWORD(3)</i>.</dd> 
<dt>CURLOPT_PROXY_TLSAUTH_TYPE</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_TLSAUTH_TYPE(3)</i>.</dd> 
<dt>CURLOPT_PROXY_TLSAUTH_USERNAME</dt> 
<dd>Introduced in 7.52.0. See <i>CURLOPT_PROXY_TLSAUTH_USERNAME(3)</i>.</dd> 
<dt>CURLOPT_PROXY_TRANSFER_MODE</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curlopt_proxy_transfer_mode/">CURLOPT_PROXY_TRANSFER_MODE</a>(3)</i>.</dd> 
<dt>CURLOPT_PROXYAUTH</dt> 
<dd>Introduced in 7.10.7. See <i><a href="/docs/linux/man/3-curlopt_proxyauth/">CURLOPT_PROXYAUTH</a>(3)</i>.</dd> 
<dt>CURLOPT_PROXYHEADER</dt> 
<dd>Introduced in 7.37.0. See <i><a href="/docs/linux/man/3-curlopt_proxyheader/">CURLOPT_PROXYHEADER</a>(3)</i>.</dd> 
<dt>CURLOPT_PROXYPASSWORD</dt> 
<dd>Introduced in 7.19.1. See <i><a href="/docs/linux/man/3-curlopt_proxypassword/">CURLOPT_PROXYPASSWORD</a>(3)</i>.</dd> 
<dt>CURLOPT_PROXYPORT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_proxyport/">CURLOPT_PROXYPORT</a>(3)</i>.</dd> 
<dt>CURLOPT_PROXYTYPE</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i>.</dd> 
<dt>CURLOPT_PROXYUSERNAME</dt> 
<dd>Introduced in 7.19.1. See <i><a href="/docs/linux/man/3-curlopt_proxyusername/">CURLOPT_PROXYUSERNAME</a>(3)</i>.</dd> 
<dt>CURLOPT_PROXYUSERPWD</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_proxyuserpwd/">CURLOPT_PROXYUSERPWD</a>(3)</i>.</dd> 
<dt>CURLOPT_PUT</dt> 
<dd>Introduced in 7.1. Deprecated since 7.12.1.</dd> 
<dt>CURLOPT_QUICK_EXIT</dt> 
<dd>Introduced in 7.87.0. See <i>CURLOPT_QUICK_EXIT(3)</i>.</dd> 
<dt>CURLOPT_QUOTE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_quote/">CURLOPT_QUOTE</a>(3)</i>.</dd> 
<dt>CURLOPT_RANDOM_FILE</dt> 
<dd>Introduced in 7.7. Deprecated since 7.84.0.</dd> 
<dt>CURLOPT_RANGE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_range/">CURLOPT_RANGE</a>(3)</i>.</dd> 
<dt>CURLOPT_READDATA</dt> 
<dd>Introduced in 7.9.7. See <i><a href="/docs/linux/man/3-curlopt_readdata/">CURLOPT_READDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_READFUNCTION</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_readfunction/">CURLOPT_READFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_REDIR_PROTOCOLS</dt> 
<dd>Introduced in 7.19.4. Deprecated since 7.85.0.</dd> 
<dt>CURLOPT_REDIR_PROTOCOLS_STR</dt> 
<dd>Introduced in 7.85.0. See <i>CURLOPT_REDIR_PROTOCOLS_STR(3)</i>.</dd> 
<dt>CURLOPT_REFERER</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_referer/">CURLOPT_REFERER</a>(3)</i>.</dd> 
<dt>CURLOPT_REQUEST_TARGET</dt> 
<dd>Introduced in 7.55.0. See <i>CURLOPT_REQUEST_TARGET(3)</i>.</dd> 
<dt>CURLOPT_RESOLVE</dt> 
<dd>Introduced in 7.21.3. See <i><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a>(3)</i>.</dd> 
<dt>CURLOPT_RESOLVER_START_DATA</dt> 
<dd>Introduced in 7.59.0. See <i>CURLOPT_RESOLVER_START_DATA(3)</i>.</dd> 
<dt>CURLOPT_RESOLVER_START_FUNCTION</dt> 
<dd>Introduced in 7.59.0. See <i>CURLOPT_RESOLVER_START_FUNCTION(3)</i>.</dd> 
<dt>CURLOPT_RESUME_FROM</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_resume_from/">CURLOPT_RESUME_FROM</a>(3)</i>.</dd> 
<dt>CURLOPT_RESUME_FROM_LARGE</dt> 
<dd>Introduced in 7.11.0. See <i><a href="/docs/linux/man/3-curlopt_resume_from_large/">CURLOPT_RESUME_FROM_LARGE</a>(3)</i>.</dd> 
<dt>CURLOPT_RTSP_CLIENT_CSEQ</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_client_cseq/">CURLOPT_RTSP_CLIENT_CSEQ</a>(3)</i>.</dd> 
<dt>CURLOPT_RTSP_REQUEST</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_request/">CURLOPT_RTSP_REQUEST</a>(3)</i>.</dd> 
<dt>CURLOPT_RTSP_SERVER_CSEQ</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_server_cseq/">CURLOPT_RTSP_SERVER_CSEQ</a>(3)</i>.</dd> 
<dt>CURLOPT_RTSP_SESSION_ID</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_session_id/">CURLOPT_RTSP_SESSION_ID</a>(3)</i>.</dd> 
<dt>CURLOPT_RTSP_STREAM_URI</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_stream_uri/">CURLOPT_RTSP_STREAM_URI</a>(3)</i>.</dd> 
<dt>CURLOPT_RTSP_TRANSPORT</dt> 
<dd>Introduced in 7.20.0. See <i><a href="/docs/linux/man/3-curlopt_rtsp_transport/">CURLOPT_RTSP_TRANSPORT</a>(3)</i>.</dd> 
<dt>CURLOPT_RTSPHEADER</dt> 
<dd>Introduced in 7.20.0. See CURLOPT_HTTPHEADER.</dd> 
<dt>CURLOPT_SASL_AUTHZID</dt> 
<dd>Introduced in 7.66.0. See <i>CURLOPT_SASL_AUTHZID(3)</i>.</dd> 
<dt>CURLOPT_SASL_IR</dt> 
<dd>Introduced in 7.31.0. See <i><a href="/docs/linux/man/3-curlopt_sasl_ir/">CURLOPT_SASL_IR</a>(3)</i>.</dd> 
<dt>CURLOPT_SEEKDATA</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curlopt_seekdata/">CURLOPT_SEEKDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_SEEKFUNCTION</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curlopt_seekfunction/">CURLOPT_SEEKFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_SERVER_RESPONSE_TIMEOUT</dt> 
<dd>Introduced in 7.20.0. See <i>CURLOPT_SERVER_RESPONSE_TIMEOUT(3)</i>.</dd> 
<dt>CURLOPT_SERVER_RESPONSE_TIMEOUT_MS</dt> 
<dd>Introduced in 8.6.0. See <i>CURLOPT_SERVER_RESPONSE_TIMEOUT_MS(3)</i>.</dd> 
<dt>CURLOPT_SERVICE_NAME</dt> 
<dd>Introduced in 7.43.0. See <i>CURLOPT_SERVICE_NAME(3)</i>.</dd> 
<dt>CURLOPT_SHARE</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curlopt_share/">CURLOPT_SHARE</a>(3)</i>.</dd> 
<dt>CURLOPT_SOCKOPTDATA</dt> 
<dd>Introduced in 7.16.0. See <i><a href="/docs/linux/man/3-curlopt_sockoptdata/">CURLOPT_SOCKOPTDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_SOCKOPTFUNCTION</dt> 
<dd>Introduced in 7.16.0. See <i><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_SOCKS5_AUTH</dt> 
<dd>Introduced in 7.55.0. See <i>CURLOPT_SOCKS5_AUTH(3)</i>.</dd> 
<dt>CURLOPT_SOCKS5_GSSAPI_NEC</dt> 
<dd>Introduced in 7.19.4. See <i><a href="/docs/linux/man/3-curlopt_socks5_gssapi_nec/">CURLOPT_SOCKS5_GSSAPI_NEC</a>(3)</i>.</dd> 
<dt>CURLOPT_SOCKS5_GSSAPI_SERVICE</dt> 
<dd>Introduced in 7.19.4. Deprecated since 7.49.0.</dd> 
<dt>CURLOPT_SOURCE_HOST</dt> 
<dd>Introduced in 7.12.1. Last used in 7.15.5.</dd> 
<dt>CURLOPT_SOURCE_PATH</dt> 
<dd>Introduced in 7.12.1. Last used in 7.15.5.</dd> 
<dt>CURLOPT_SOURCE_PORT</dt> 
<dd>Introduced in 7.12.1. Last used in 7.15.5.</dd> 
<dt>CURLOPT_SOURCE_POSTQUOTE</dt> 
<dd>Introduced in 7.12.1. Last used in 7.15.5.</dd> 
<dt>CURLOPT_SOURCE_PREQUOTE</dt> 
<dd>Introduced in 7.12.1. Last used in 7.15.5.</dd> 
<dt>CURLOPT_SOURCE_QUOTE</dt> 
<dd>Introduced in 7.13.0. Last used in 7.15.5.</dd> 
<dt>CURLOPT_SOURCE_URL</dt> 
<dd>Introduced in 7.13.0. Last used in 7.15.5.</dd> 
<dt>CURLOPT_SOURCE_USERPWD</dt> 
<dd>Introduced in 7.12.1. Last used in 7.15.5.</dd> 
<dt>CURLOPT_SSH_AUTH_TYPES</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLOPT_SSH_COMPRESSION</dt> 
<dd>Introduced in 7.56.0. See <i>CURLOPT_SSH_COMPRESSION(3)</i>.</dd> 
<dt>CURLOPT_SSH_HOST_PUBLIC_KEY_MD5</dt> 
<dd>Introduced in 7.17.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_host_public_key_md5/">CURLOPT_SSH_HOST_PUBLIC_KEY_MD5</a>(3)</i>.</dd> 
<dt>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256</dt> 
<dd>Introduced in 7.80.0. See <i>CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256(3)</i>.</dd> 
<dt>CURLOPT_SSH_HOSTKEYDATA</dt> 
<dd>Introduced in 7.84.0. See <i>CURLOPT_SSH_HOSTKEYDATA(3)</i>.</dd> 
<dt>CURLOPT_SSH_HOSTKEYFUNCTION</dt> 
<dd>Introduced in 7.84.0. See <i>CURLOPT_SSH_HOSTKEYFUNCTION(3)</i>.</dd> 
<dt>CURLOPT_SSH_KEYDATA</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keydata/">CURLOPT_SSH_KEYDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_SSH_KEYFUNCTION</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_keyfunction/">CURLOPT_SSH_KEYFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_SSH_KNOWNHOSTS</dt> 
<dd>Introduced in 7.19.6. See <i><a href="/docs/linux/man/3-curlopt_ssh_knownhosts/">CURLOPT_SSH_KNOWNHOSTS</a>(3)</i>.</dd> 
<dt>CURLOPT_SSH_PRIVATE_KEYFILE</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_private_keyfile/">CURLOPT_SSH_PRIVATE_KEYFILE</a>(3)</i>.</dd> 
<dt>CURLOPT_SSH_PUBLIC_KEYFILE</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_public_keyfile/">CURLOPT_SSH_PUBLIC_KEYFILE</a>(3)</i>.</dd> 
<dt>CURLOPT_SSL_CIPHER_LIST</dt> 
<dd>Introduced in 7.9. See <i><a href="/docs/linux/man/3-curlopt_ssl_cipher_list/">CURLOPT_SSL_CIPHER_LIST</a>(3)</i>.</dd> 
<dt>CURLOPT_SSL_CTX_DATA</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curlopt_ssl_ctx_data/">CURLOPT_SSL_CTX_DATA</a>(3)</i>.</dd> 
<dt>CURLOPT_SSL_CTX_FUNCTION</dt> 
<dd>Introduced in 7.10.6. See <i><a href="/docs/linux/man/3-curlopt_ssl_ctx_function/">CURLOPT_SSL_CTX_FUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_SSL_EC_CURVES</dt> 
<dd>Introduced in 7.73.0. See <i>CURLOPT_SSL_EC_CURVES(3)</i>.</dd> 
<dt>CURLOPT_SSL_ENABLE_ALPN</dt> 
<dd>Introduced in 7.36.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_enable_alpn/">CURLOPT_SSL_ENABLE_ALPN</a>(3)</i>.</dd> 
<dt>CURLOPT_SSL_ENABLE_NPN</dt> 
<dd>Introduced in 7.36.0. Deprecated since 7.86.0.</dd> 
<dt>CURLOPT_SSL_FALSESTART</dt> 
<dd>Introduced in 7.42.0. Deprecated since 8.15.0.</dd> 
<dt>CURLOPT_SSL_OPTIONS</dt> 
<dd>Introduced in 7.25.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i>.</dd> 
<dt>CURLOPT_SSL_SESSIONID_CACHE</dt> 
<dd>Introduced in 7.16.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_sessionid_cache/">CURLOPT_SSL_SESSIONID_CACHE</a>(3)</i>.</dd> 
<dt>CURLOPT_SSL_SIGNATURE_ALGORITHMS</dt> 
<dd>Introduced in 8.14.0. See <i>CURLOPT_SSL_SIGNATURE_ALGORITHMS(3)</i>.</dd> 
<dt>CURLOPT_SSL_VERIFYHOST</dt> 
<dd>Introduced in 7.8.1. See <i><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a>(3)</i>.</dd> 
<dt>CURLOPT_SSL_VERIFYPEER</dt> 
<dd>Introduced in 7.4.2. See <i><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a>(3)</i>.</dd> 
<dt>CURLOPT_SSL_VERIFYSTATUS</dt> 
<dd>Introduced in 7.41.0. See <i>CURLOPT_SSL_VERIFYSTATUS(3)</i>.</dd> 
<dt>CURLOPT_SSLCERT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_sslcert/">CURLOPT_SSLCERT</a>(3)</i>.</dd> 
<dt>CURLOPT_SSLCERT_BLOB</dt> 
<dd>Introduced in 7.71.0. See <i>CURLOPT_SSLCERT_BLOB(3)</i>.</dd> 
<dt>CURLOPT_SSLCERTPASSWD</dt> 
<dd>Introduced in 7.1.1. Deprecated since 7.17.0.</dd> 
<dt>CURLOPT_SSLCERTTYPE</dt> 
<dd>Introduced in 7.9.3. See <i><a href="/docs/linux/man/3-curlopt_sslcerttype/">CURLOPT_SSLCERTTYPE</a>(3)</i>.</dd> 
<dt>CURLOPT_SSLENGINE</dt> 
<dd>Introduced in 7.9.3. See <i><a href="/docs/linux/man/3-curlopt_sslengine/">CURLOPT_SSLENGINE</a>(3)</i>.</dd> 
<dt>CURLOPT_SSLENGINE_DEFAULT</dt> 
<dd>Introduced in 7.9.3. See <i><a href="/docs/linux/man/3-curlopt_sslengine_default/">CURLOPT_SSLENGINE_DEFAULT</a>(3)</i>.</dd> 
<dt>CURLOPT_SSLKEY</dt> 
<dd>Introduced in 7.9.3. See <i><a href="/docs/linux/man/3-curlopt_sslkey/">CURLOPT_SSLKEY</a>(3)</i>.</dd> 
<dt>CURLOPT_SSLKEY_BLOB</dt> 
<dd>Introduced in 7.71.0. See <i>CURLOPT_SSLKEY_BLOB(3)</i>.</dd> 
<dt>CURLOPT_SSLKEYPASSWD</dt> 
<dd>Introduced in 7.9.3. Deprecated since 7.17.0.</dd> 
<dt>CURLOPT_SSLKEYTYPE</dt> 
<dd>Introduced in 7.9.3. See <i><a href="/docs/linux/man/3-curlopt_sslkeytype/">CURLOPT_SSLKEYTYPE</a>(3)</i>.</dd> 
<dt>CURLOPT_SSLVERSION</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a>(3)</i>.</dd> 
<dt>CURLOPT_STDERR</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a>(3)</i>.</dd> 
<dt>CURLOPT_STREAM_DEPENDS</dt> 
<dd>Introduced in 7.46.0. Deprecated since 8.21.0.</dd> 
<dt>CURLOPT_STREAM_DEPENDS_E</dt> 
<dd>Introduced in 7.46.0. Deprecated since 8.21.0.</dd> 
<dt>CURLOPT_STREAM_WEIGHT</dt> 
<dd>Introduced in 7.46.0. See <i>CURLOPT_STREAM_WEIGHT(3)</i>.</dd> 
<dt>CURLOPT_SUPPRESS_CONNECT_HEADERS</dt> 
<dd>Introduced in 7.54.0. See <i>CURLOPT_SUPPRESS_CONNECT_HEADERS(3)</i>.</dd> 
<dt>CURLOPT_TCP_FASTOPEN</dt> 
<dd>Introduced in 7.49.0. See <i>CURLOPT_TCP_FASTOPEN(3)</i>.</dd> 
<dt>CURLOPT_TCP_KEEPALIVE</dt> 
<dd>Introduced in 7.25.0. See <i><a href="/docs/linux/man/3-curlopt_tcp_keepalive/">CURLOPT_TCP_KEEPALIVE</a>(3)</i>.</dd> 
<dt>CURLOPT_TCP_KEEPCNT</dt> 
<dd>Introduced in 8.9.0. See <i>CURLOPT_TCP_KEEPCNT(3)</i>.</dd> 
<dt>CURLOPT_TCP_KEEPIDLE</dt> 
<dd>Introduced in 7.25.0. See <i><a href="/docs/linux/man/3-curlopt_tcp_keepidle/">CURLOPT_TCP_KEEPIDLE</a>(3)</i>.</dd> 
<dt>CURLOPT_TCP_KEEPINTVL</dt> 
<dd>Introduced in 7.25.0. See <i><a href="/docs/linux/man/3-curlopt_tcp_keepintvl/">CURLOPT_TCP_KEEPINTVL</a>(3)</i>.</dd> 
<dt>CURLOPT_TCP_NODELAY</dt> 
<dd>Introduced in 7.11.2. See <i><a href="/docs/linux/man/3-curlopt_tcp_nodelay/">CURLOPT_TCP_NODELAY</a>(3)</i>.</dd> 
<dt>CURLOPT_TELNETOPTIONS</dt> 
<dd>Introduced in 7.7. See <i><a href="/docs/linux/man/3-curlopt_telnetoptions/">CURLOPT_TELNETOPTIONS</a>(3)</i>.</dd> 
<dt>CURLOPT_TFTP_BLKSIZE</dt> 
<dd>Introduced in 7.19.4. See <i><a href="/docs/linux/man/3-curlopt_tftp_blksize/">CURLOPT_TFTP_BLKSIZE</a>(3)</i>.</dd> 
<dt>CURLOPT_TFTP_NO_OPTIONS</dt> 
<dd>Introduced in 7.48.0. See <i>CURLOPT_TFTP_NO_OPTIONS(3)</i>.</dd> 
<dt>CURLOPT_TIMECONDITION</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_timecondition/">CURLOPT_TIMECONDITION</a>(3)</i>.</dd> 
<dt>CURLOPT_TIMEOUT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_timeout/">CURLOPT_TIMEOUT</a>(3)</i>.</dd> 
<dt>CURLOPT_TIMEOUT_MS</dt> 
<dd>Introduced in 7.16.2. See <i><a href="/docs/linux/man/3-curlopt_timeout_ms/">CURLOPT_TIMEOUT_MS</a>(3)</i>.</dd> 
<dt>CURLOPT_TIMEVALUE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_timevalue/">CURLOPT_TIMEVALUE</a>(3)</i>.</dd> 
<dt>CURLOPT_TIMEVALUE_LARGE</dt> 
<dd>Introduced in 7.59.0. See <i>CURLOPT_TIMEVALUE_LARGE(3)</i>.</dd> 
<dt>CURLOPT_TLS13_CIPHERS</dt> 
<dd>Introduced in 7.61.0. See <i>CURLOPT_TLS13_CIPHERS(3)</i>.</dd> 
<dt>CURLOPT_TLSAUTH_PASSWORD</dt> 
<dd>Introduced in 7.21.4. See <i><a href="/docs/linux/man/3-curlopt_tlsauth_password/">CURLOPT_TLSAUTH_PASSWORD</a>(3)</i>.</dd> 
<dt>CURLOPT_TLSAUTH_TYPE</dt> 
<dd>Introduced in 7.21.4. See <i><a href="/docs/linux/man/3-curlopt_tlsauth_type/">CURLOPT_TLSAUTH_TYPE</a>(3)</i>.</dd> 
<dt>CURLOPT_TLSAUTH_USERNAME</dt> 
<dd>Introduced in 7.21.4. See <i><a href="/docs/linux/man/3-curlopt_tlsauth_username/">CURLOPT_TLSAUTH_USERNAME</a>(3)</i>.</dd> 
<dt>CURLOPT_TRAILERDATA</dt> 
<dd>Introduced in 7.64.0. See <i>CURLOPT_TRAILERDATA(3)</i>.</dd> 
<dt>CURLOPT_TRAILERFUNCTION</dt> 
<dd>Introduced in 7.64.0. See <i>CURLOPT_TRAILERFUNCTION(3)</i>.</dd> 
<dt>CURLOPT_TRANSFER_ENCODING</dt> 
<dd>Introduced in 7.21.6. See <i><a href="/docs/linux/man/3-curlopt_transfer_encoding/">CURLOPT_TRANSFER_ENCODING</a>(3)</i>.</dd> 
<dt>CURLOPT_TRANSFERTEXT</dt> 
<dd>Introduced in 7.1.1. See <i><a href="/docs/linux/man/3-curlopt_transfertext/">CURLOPT_TRANSFERTEXT</a>(3)</i>.</dd> 
<dt>CURLOPT_UNIX_SOCKET_PATH</dt> 
<dd>Introduced in 7.40.0. See <i><a href="/docs/linux/man/3-curlopt_unix_socket_path/">CURLOPT_UNIX_SOCKET_PATH</a>(3)</i>.</dd> 
<dt>CURLOPT_UNRESTRICTED_AUTH</dt> 
<dd>Introduced in 7.10.4. See <i><a href="/docs/linux/man/3-curlopt_unrestricted_auth/">CURLOPT_UNRESTRICTED_AUTH</a>(3)</i>.</dd> 
<dt>CURLOPT_UPKEEP_INTERVAL_MS</dt> 
<dd>Introduced in 7.62.0. See <i>CURLOPT_UPKEEP_INTERVAL_MS(3)</i>.</dd> 
<dt>CURLOPT_UPLOAD</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a>(3)</i>.</dd> 
<dt>CURLOPT_UPLOAD_BUFFERSIZE</dt> 
<dd>Introduced in 7.62.0. See <i>CURLOPT_UPLOAD_BUFFERSIZE(3)</i>.</dd> 
<dt>CURLOPT_UPLOAD_FLAGS</dt> 
<dd>Introduced in 8.13.0. See <i>CURLOPT_UPLOAD_FLAGS(3)</i>.</dd> 
<dt>CURLOPT_URL</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i>.</dd> 
<dt>CURLOPT_USE_SSL</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>.</dd> 
<dt>CURLOPT_USERAGENT</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_useragent/">CURLOPT_USERAGENT</a>(3)</i>.</dd> 
<dt>CURLOPT_USERNAME</dt> 
<dd>Introduced in 7.19.1. See <i><a href="/docs/linux/man/3-curlopt_username/">CURLOPT_USERNAME</a>(3)</i>.</dd> 
<dt>CURLOPT_USERPWD</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_userpwd/">CURLOPT_USERPWD</a>(3)</i>.</dd> 
<dt>CURLOPT_VERBOSE</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a>(3)</i>.</dd> 
<dt>CURLOPT_WILDCARDMATCH</dt> 
<dd>Introduced in 7.21.0. See <i><a href="/docs/linux/man/3-curlopt_wildcardmatch/">CURLOPT_WILDCARDMATCH</a>(3)</i>.</dd> 
<dt>CURLOPT_WRITEDATA</dt> 
<dd>Introduced in 7.9.7. See <i><a href="/docs/linux/man/3-curlopt_writedata/">CURLOPT_WRITEDATA</a>(3)</i>.</dd> 
<dt>CURLOPT_WRITEFUNCTION</dt> 
<dd>Introduced in 7.1. See <i><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_WRITEHEADER</dt> 
<dd>Introduced in 7.1. See CURLOPT_HEADERDATA.</dd> 
<dt>CURLOPT_WRITEINFO</dt> 
<dd>Introduced in 7.1.</dd> 
<dt>CURLOPT_WS_OPTIONS</dt> 
<dd>Introduced in 7.86.0. See <i>CURLOPT_WS_OPTIONS(3)</i>.</dd> 
<dt>CURLOPT_XFERINFODATA</dt> 
<dd>Introduced in 7.32.0. See <i><a href="/docs/linux/man/3-curlopt_xferinfodata/">CURLOPT_XFERINFODATA</a>(3)</i>.</dd> 
<dt>CURLOPT_XFERINFOFUNCTION</dt> 
<dd>Introduced in 7.32.0. See <i><a href="/docs/linux/man/3-curlopt_xferinfofunction/">CURLOPT_XFERINFOFUNCTION</a>(3)</i>.</dd> 
<dt>CURLOPT_XOAUTH2_BEARER</dt> 
<dd>Introduced in 7.33.0. See <i><a href="/docs/linux/man/3-curlopt_xoauth2_bearer/">CURLOPT_XOAUTH2_BEARER</a>(3)</i>.</dd> 
<dt>CURLOPTDEPRECATED</dt> 
<dd>Introduced in 7.87.0.</dd> 
<dt>CURLOPTTYPE_BLOB</dt> 
<dd>Introduced in 7.71.0.</dd> 
<dt>CURLOPTTYPE_CBPOINT</dt> 
<dd>Introduced in 7.73.0.</dd> 
<dt>CURLOPTTYPE_FUNCTIONPOINT</dt> 
<dd>Introduced in 7.1.</dd> 
<dt>CURLOPTTYPE_LONG</dt> 
<dd>Introduced in 7.1.</dd> 
<dt>CURLOPTTYPE_OBJECTPOINT</dt> 
<dd>Introduced in 7.1.</dd> 
<dt>CURLOPTTYPE_OFF_T</dt> 
<dd>Introduced in 7.11.0.</dd> 
<dt>CURLOPTTYPE_SLISTPOINT</dt> 
<dd>Introduced in 7.65.2.</dd> 
<dt>CURLOPTTYPE_STRINGPOINT</dt> 
<dd>Introduced in 7.46.0.</dd> 
<dt>CURLOPTTYPE_VALUES</dt> 
<dd>Introduced in 7.73.0.</dd> 
<dt>CURLOT_BLOB</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLOT_CBPTR</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLOT_FLAG_ALIAS</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLOT_FUNCTION</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLOT_LONG</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLOT_OBJECT</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLOT_OFF_T</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLOT_SLIST</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLOT_STRING</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLOT_VALUES</dt> 
<dd>Introduced in 7.73.0. See <i>curl_easy_option_next(3)</i>.</dd> 
<dt>CURLPAUSE_ALL</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i>.</dd> 
<dt>CURLPAUSE_CONT</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i>.</dd> 
<dt>CURLPAUSE_RECV</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i>.</dd> 
<dt>CURLPAUSE_RECV_CONT</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i>.</dd> 
<dt>CURLPAUSE_SEND</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i>.</dd> 
<dt>CURLPAUSE_SEND_CONT</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curl_easy_pause/">curl_easy_pause</a>(3)</i>.</dd> 
<dt>CURLPIPE_HTTP1</dt> 
<dd>Introduced in 7.43.0. See <i><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a>(3)</i>.</dd> 
<dt>CURLPIPE_MULTIPLEX</dt> 
<dd>Introduced in 7.43.0. See <i><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a>(3)</i>.</dd> 
<dt>CURLPIPE_NOTHING</dt> 
<dd>Introduced in 7.43.0. See <i><a href="/docs/linux/man/3-curlmopt_pipelining/">CURLMOPT_PIPELINING</a>(3)</i>.</dd> 
<dt>CURLPROTO_ALL</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_DICT</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_FILE</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_FTP</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_FTPS</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_GOPHER</dt> 
<dd>Introduced in 7.21.2. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_GOPHERS</dt> 
<dd>Introduced in 7.75.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_HTTP</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_HTTPS</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_IMAP</dt> 
<dd>Introduced in 7.20.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_IMAPS</dt> 
<dd>Introduced in 7.20.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_LDAP</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_LDAPS</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_MQTT</dt> 
<dd>Introduced in 7.71.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_POP3</dt> 
<dd>Introduced in 7.20.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_POP3S</dt> 
<dd>Introduced in 7.20.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_RTMP</dt> 
<dd>Introduced in 7.21.0. Deprecated since 8.20.0.</dd> 
<dt>CURLPROTO_RTMPE</dt> 
<dd>Introduced in 7.21.0. Deprecated since 8.20.0.</dd> 
<dt>CURLPROTO_RTMPS</dt> 
<dd>Introduced in 7.21.0. Deprecated since 8.20.0.</dd> 
<dt>CURLPROTO_RTMPT</dt> 
<dd>Introduced in 7.21.0. Deprecated since 8.20.0.</dd> 
<dt>CURLPROTO_RTMPTE</dt> 
<dd>Introduced in 7.21.0. Deprecated since 8.20.0.</dd> 
<dt>CURLPROTO_RTMPTS</dt> 
<dd>Introduced in 7.21.0. Deprecated since 8.20.0.</dd> 
<dt>CURLPROTO_RTSP</dt> 
<dd>Introduced in 7.20.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_SCP</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_SFTP</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_SMB</dt> 
<dd>Introduced in 7.40.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_SMBS</dt> 
<dd>Introduced in 7.40.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_SMTP</dt> 
<dd>Introduced in 7.20.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_SMTPS</dt> 
<dd>Introduced in 7.20.0. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_TELNET</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROTO_TFTP</dt> 
<dd>Introduced in 7.19.4. See <i>CURLINFO_PROTOCOL(3)</i>.</dd> 
<dt>CURLPROXY_HTTP</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i>.</dd> 
<dt>CURLPROXY_HTTP_1_0</dt> 
<dd>Introduced in 7.19.4. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i>.</dd> 
<dt>CURLPROXY_HTTPS</dt> 
<dd>Introduced in 7.52.0. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i>.</dd> 
<dt>CURLPROXY_HTTPS2</dt> 
<dd>Introduced in 8.1.0. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i>.</dd> 
<dt>CURLPROXY_SOCKS4</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i>.</dd> 
<dt>CURLPROXY_SOCKS4A</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i>.</dd> 
<dt>CURLPROXY_SOCKS5</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i>.</dd> 
<dt>CURLPROXY_SOCKS5_HOSTNAME</dt> 
<dd>Introduced in 7.18.0. See <i><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a>(3)</i>.</dd> 
<dt>CURLPX_BAD_ADDRESS_TYPE</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_BAD_VERSION</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_CLOSED</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_GSSAPI</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_GSSAPI_PERMSG</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_GSSAPI_PROTECTION</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_IDENTD</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_IDENTD_DIFFER</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_LONG_HOSTNAME</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_LONG_PASSWD</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_LONG_USER</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_NO_AUTH</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_OK</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_RECV_ADDRESS</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_RECV_AUTH</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_RECV_CONNECT</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_RECV_REQACK</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REPLY_ADDRESS_TYPE_NOT_SUPPORTED</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REPLY_COMMAND_NOT_SUPPORTED</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REPLY_CONNECTION_REFUSED</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REPLY_GENERAL_SERVER_FAILURE</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REPLY_HOST_UNREACHABLE</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REPLY_NETWORK_UNREACHABLE</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REPLY_NOT_ALLOWED</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REPLY_TTL_EXPIRED</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REPLY_UNASSIGNED</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_REQUEST_FAILED</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_RESOLVE_HOST</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_SEND_AUTH</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_SEND_CONNECT</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_SEND_REQUEST</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_UNKNOWN_FAIL</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_UNKNOWN_MODE</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLPX_USER_REJECTED</dt> 
<dd>Introduced in 7.73.0. See <i>CURLINFO_PROXY_ERROR(3)</i>.</dd> 
<dt>CURLSHE_BAD_OPTION</dt> 
<dd>Introduced in 7.10.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLSHE_IN_USE</dt> 
<dd>Introduced in 7.10.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLSHE_INVALID</dt> 
<dd>Introduced in 7.10.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLSHE_NOMEM</dt> 
<dd>Introduced in 7.12.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLSHE_NOT_BUILT_IN</dt> 
<dd>Introduced in 7.23.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLSHE_OK</dt> 
<dd>Introduced in 7.10.3. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLSHOPT_LOCKFUNC</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_LOCKFUNC(3)</i>.</dd> 
<dt>CURLSHOPT_NONE</dt> 
<dd>Introduced in 7.10.3. See <i><a href="/docs/linux/man/3-curl_share_setopt/">curl_share_setopt</a>(3)</i>.</dd> 
<dt>CURLSHOPT_SHARE</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_SHARE(3)</i>.</dd> 
<dt>CURLSHOPT_UNLOCKFUNC</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_UNLOCKFUNC(3)</i>.</dd> 
<dt>CURLSHOPT_UNSHARE</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_UNSHARE(3)</i>.</dd> 
<dt>CURLSHOPT_USERDATA</dt> 
<dd>Introduced in 7.10.3. See <i>CURLSHOPT_USERDATA(3)</i>.</dd> 
<dt>CURLSOCKTYPE_ACCEPT</dt> 
<dd>Introduced in 7.28.0. See <i><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a>(3)</i>.</dd> 
<dt>CURLSOCKTYPE_IPCXN</dt> 
<dd>Introduced in 7.16.0. See <i><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a>(3)</i>.</dd> 
<dt>CURLSSH_AUTH_AGENT</dt> 
<dd>Introduced in 7.28.0. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLSSH_AUTH_ANY</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLSSH_AUTH_DEFAULT</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLSSH_AUTH_GSSAPI</dt> 
<dd>Introduced in 7.58.0. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLSSH_AUTH_HOST</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLSSH_AUTH_KEYBOARD</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLSSH_AUTH_NONE</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLSSH_AUTH_PASSWORD</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLSSH_AUTH_PUBLICKEY</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curlopt_ssh_auth_types/">CURLOPT_SSH_AUTH_TYPES</a>(3)</i>.</dd> 
<dt>CURLSSLBACKEND_AWSLC</dt> 
<dd>Introduced in 8.1.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_AXTLS</dt> 
<dd>Introduced in 7.38.0. Deprecated since 7.61.0.</dd> 
<dt>CURLSSLBACKEND_BEARSSL</dt> 
<dd>Introduced in 7.68.0. Deprecated since 8.15.0.</dd> 
<dt>CURLSSLBACKEND_BORINGSSL</dt> 
<dd>Introduced in 7.49.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_CYASSL</dt> 
<dd>Introduced in 7.34.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_DARWINSSL</dt> 
<dd>Introduced in 7.34.0. Deprecated since 7.64.1.</dd> 
<dt>CURLSSLBACKEND_GNUTLS</dt> 
<dd>Introduced in 7.34.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_GSKIT</dt> 
<dd>Introduced in 7.34.0. Deprecated since 8.3.0.</dd> 
<dt>CURLSSLBACKEND_LIBRESSL</dt> 
<dd>Introduced in 7.49.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_MBEDTLS</dt> 
<dd>Introduced in 7.46.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_MESALINK</dt> 
<dd>Introduced in 7.62.0. Deprecated since 7.82.0.</dd> 
<dt>CURLSSLBACKEND_NONE</dt> 
<dd>Introduced in 7.34.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_NSS</dt> 
<dd>Introduced in 7.34.0. Deprecated since 8.3.0.</dd> 
<dt>CURLSSLBACKEND_OPENSSL</dt> 
<dd>Introduced in 7.34.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_POLARSSL</dt> 
<dd>Introduced in 7.34.0. Deprecated since 7.69.0.</dd> 
<dt>CURLSSLBACKEND_QSOSSL</dt> 
<dd>Introduced in 7.34.0. Last used in 7.38.0.</dd> 
<dt>CURLSSLBACKEND_RUSTLS</dt> 
<dd>Introduced in 7.76.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_SCHANNEL</dt> 
<dd>Introduced in 7.34.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLBACKEND_SECURETRANSPORT</dt> 
<dd>Introduced in 7.64.1. Deprecated since 8.15.0.</dd> 
<dt>CURLSSLBACKEND_WOLFSSL</dt> 
<dd>Introduced in 7.49.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLOPT_ALLOW_BEAST</dt> 
<dd>Introduced in 7.25.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i>.</dd> 
<dt>CURLSSLOPT_AUTO_CLIENT_CERT</dt> 
<dd>Introduced in 7.77.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i>.</dd> 
<dt>CURLSSLOPT_EARLYDATA</dt> 
<dd>Introduced in 8.11.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i>.</dd> 
<dt>CURLSSLOPT_NATIVE_CA</dt> 
<dd>Introduced in 7.71.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i>.</dd> 
<dt>CURLSSLOPT_NO_PARTIALCHAIN</dt> 
<dd>Introduced in 7.68.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i>.</dd> 
<dt>CURLSSLOPT_NO_REVOKE</dt> 
<dd>Introduced in 7.44.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i>.</dd> 
<dt>CURLSSLOPT_REVOKE_BEST_EFFORT</dt> 
<dd>Introduced in 7.70.0. See <i><a href="/docs/linux/man/3-curlopt_ssl_options/">CURLOPT_SSL_OPTIONS</a>(3)</i>.</dd> 
<dt>CURLSSLSET_NO_BACKENDS</dt> 
<dd>Introduced in 7.56.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLSET_OK</dt> 
<dd>Introduced in 7.56.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLSET_TOO_LATE</dt> 
<dd>Introduced in 7.56.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSSLSET_UNKNOWN_BACKEND</dt> 
<dd>Introduced in 7.56.0. See <i>curl_global_sslset(3)</i>.</dd> 
<dt>CURLSTS_DONE</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTSREADFUNCTION(3)</i>.</dd> 
<dt>CURLSTS_FAIL</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTSREADFUNCTION(3)</i>.</dd> 
<dt>CURLSTS_OK</dt> 
<dd>Introduced in 7.74.0. See <i>CURLOPT_HSTSREADFUNCTION(3)</i>.</dd> 
<dt>CURLU_ALLOW_SPACE</dt> 
<dd>Introduced in 7.78.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_APPENDQUERY</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_DEFAULT_PORT</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_DEFAULT_SCHEME</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_DISALLOW_USER</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_GET_EMPTY</dt> 
<dd>Introduced in 8.8.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_GUESS_SCHEME</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_NO_AUTHORITY</dt> 
<dd>Introduced in 7.67.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_NO_DEFAULT_PORT</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_NO_GUESS_SCHEME</dt> 
<dd>Introduced in 8.9.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_NON_SUPPORT_SCHEME</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_PATH_AS_IS</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_PUNY2IDN</dt> 
<dd>Introduced in 8.3.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_PUNYCODE</dt> 
<dd>Introduced in 7.88.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_URLDECODE</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLU_URLENCODE</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUE_BAD_FILE_URL</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_FRAGMENT</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_HANDLE</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_HOSTNAME</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_IPV6</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_LOGIN</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_PARTPOINTER</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_PASSWORD</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_PATH</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_PORT_NUMBER</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_QUERY</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_SCHEME</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_SLASHES</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_BAD_USER</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_LACKS_IDN</dt> 
<dd>Introduced in 7.88.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_MALFORMED_INPUT</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_NO_FRAGMENT</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_NO_HOST</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_NO_OPTIONS</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_NO_PASSWORD</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_NO_PORT</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_NO_QUERY</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_NO_SCHEME</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_NO_USER</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_NO_ZONEID</dt> 
<dd>Introduced in 7.81.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_OK</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_OUT_OF_MEMORY</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_TOO_LARGE</dt> 
<dd>Introduced in 8.6.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_UNKNOWN_PART</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_UNSUPPORTED_SCHEME</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_URLDECODE</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLUE_USER_NOT_ALLOWED</dt> 
<dd>Introduced in 7.62.0. See <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</dd> 
<dt>CURLULFLAG_ANSWERED</dt> 
<dd>Introduced in 8.13.0.</dd> 
<dt>CURLULFLAG_DELETED</dt> 
<dd>Introduced in 8.13.0.</dd> 
<dt>CURLULFLAG_DRAFT</dt> 
<dd>Introduced in 8.13.0.</dd> 
<dt>CURLULFLAG_FLAGGED</dt> 
<dd>Introduced in 8.13.0.</dd> 
<dt>CURLULFLAG_SEEN</dt> 
<dd>Introduced in 8.13.0.</dd> 
<dt>CURLUPART_FRAGMENT</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_HOST</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_OPTIONS</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_PASSWORD</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_PATH</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_PORT</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_QUERY</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_SCHEME</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_URL</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_USER</dt> 
<dd>Introduced in 7.62.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUPART_ZONEID</dt> 
<dd>Introduced in 7.65.0. See <i>curl_url_get(3)</i>.</dd> 
<dt>CURLUSESSL_ALL</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>.</dd> 
<dt>CURLUSESSL_CONTROL</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>.</dd> 
<dt>CURLUSESSL_NONE</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>.</dd> 
<dt>CURLUSESSL_TRY</dt> 
<dd>Introduced in 7.17.0. See <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>.</dd> 
<dt>CURLVERSION_EIGHTH</dt> 
<dd>Introduced in 7.72.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_ELEVENTH</dt> 
<dd>Introduced in 7.87.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_FIFTH</dt> 
<dd>Introduced in 7.57.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_FIRST</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_FOURTH</dt> 
<dd>Introduced in 7.16.1. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_NINTH</dt> 
<dd>Introduced in 7.75.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_NOW</dt> 
<dd>Introduced in 7.10. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_SECOND</dt> 
<dd>Introduced in 7.11.1. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_SEVENTH</dt> 
<dd>Introduced in 7.70.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_SIXTH</dt> 
<dd>Introduced in 7.66.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_TENTH</dt> 
<dd>Introduced in 7.77.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_THIRD</dt> 
<dd>Introduced in 7.12.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLVERSION_TWELFTH</dt> 
<dd>Introduced in 8.8.0. See <i><a href="/docs/linux/man/3-curl_version_info/">curl_version_info</a>(3)</i>.</dd> 
<dt>CURLWARNING</dt> 
<dd>Introduced in 7.66.0.</dd> 
<dt>CURLWS_BINARY</dt> 
<dd>Introduced in 7.86.0. See <i>curl_ws_send(3)</i>.</dd> 
<dt>CURLWS_CLOSE</dt> 
<dd>Introduced in 7.86.0. See <i>curl_ws_send(3)</i>.</dd> 
<dt>CURLWS_CONT</dt> 
<dd>Introduced in 7.86.0. See <i>curl_ws_send(3)</i>.</dd> 
<dt>CURLWS_NOAUTOPONG</dt> 
<dd>Introduced in 8.14.0. See <i>curl_ws_send(3)</i>.</dd> 
<dt>CURLWS_OFFSET</dt> 
<dd>Introduced in 7.86.0. See <i>curl_ws_send(3)</i>.</dd> 
<dt>CURLWS_PING</dt> 
<dd>Introduced in 7.86.0. See <i>curl_ws_send(3)</i>.</dd> 
<dt>CURLWS_PONG</dt> 
<dd>Introduced in 7.86.0. See <i>curl_ws_send(3)</i>.</dd> 
<dt>CURLWS_RAW_MODE</dt> 
<dd>Introduced in 7.86.0. See <i>curl_ws_send(3)</i>.</dd> 
<dt>CURLWS_TEXT</dt> 
<dd>Introduced in 7.86.0. See <i>curl_ws_send(3)</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3), <b><a href="/docs/linux/man/3-libcurl-easy/">libcurl-easy</a></b>(3), <b><a href="/docs/linux/man/3-libcurl-multi/">libcurl-multi</a></b>(3), <b>libcurl-security</b>(3), <b>libcurl-thread</b>(3)</p>

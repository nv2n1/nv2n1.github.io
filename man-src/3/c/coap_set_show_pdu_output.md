---
title: "coap_set_show_pdu_output(3)"
name: "coap_set_show_pdu_output"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_set_show_pdu_output/"
description: "coap_set_show_pdu_output – Work with CoAP logging"
---

<p>coap_logging, coap_log, coap_log_emerg, coap_log_alert, coap_log_crit, coap_log_err, coap_log_warn, coap_log_info, coap_log_notice, coap_log_debug, coap_log_oscore, coap_get_log_level, coap_set_log_level, coap_dtls_log, coap_dtls_get_log_level, coap_dtls_set_log_level, coap_set_log_handler, coap_log_level_desc, coap_package_name, coap_package_version, coap_package_build, coap_set_show_pdu_output, coap_show_pdu, coap_endpoint_str, coap_session_str, coap_print_addr, coap_print_ip_addr - Work with CoAP logging</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
void coap_log(coap_log_t level, const char *format, ...);
void coap_log_emerg(const char *format, ...);
void coap_log_alert(const char *format, ...);
void coap_log_crit(const char *format, ...);
void coap_log_err(const char *format, ...);
void coap_log_warn(const char *format, ...);
void coap_log_info(const char *format, ...);
void coap_log_notice(const char *format, ...);
void coap_log_debug(const char *format, ...);
void coap_log_oscore(const char *format, ...);
void coap_set_log_level(coap_log_t level);
coap_log_t coap_get_log_level(void);
void coap_dtls_log(coap_log_t level, const char *format, ...);
void coap_dtls_set_log_level(coap_log_t level);
coap_log_t coap_dtls_get_log_level(void);
void coap_set_log_handler(coap_log_handler_t handler);
const char *coap_log_level_desc(coap_log_t level);
const char *coap_package_name(void);
const char *coap_package_version(void);
const char *coap_package_build(void);
void coap_set_show_pdu_output(int use_fprintf);
void coap_show_pdu(coap_log_t level, const coap_pdu_t *pdu);
const char *coap_endpoint_str(const coap_endpoint_t *endpoint);
const char *coap_session_str(const coap_session_t *session);
size_t coap_print_addr(const coap_address_t *address, unsigned char *buffer, size_t length);
const char *coap_print_ip_addr(const coap_address_t *address, char *buffer, size_t length);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>The logging sub-system supports logging at different levels, and depending on the selected logging level, outputs the appropriate information.</p>
<p>Logging by default is to stderr or stdout depending on the logging level of the log entry. It is possible to send the logging information to an application logging callback handler for processing by the application.</p>
<p>Logging levels (<b>coap_log_t</b>) are defined as follows (based on the <b>syslog</b>() names and values):</p>
<p><b>COAP_LOG_EMERG</b></p>
<p>Emergency level (0).</p>
<p><b>COAP_LOG_ALERT</b></p>
<p>Alert level (1).</p>
<p><b>COAP_LOG_CRIT</b></p>
<p>Critical level (2).</p>
<p><b>COAP_LOG_ERR</b></p>
<p>Error level (3).</p>
<p><b>COAP_LOG_WARN</b></p>
<p>Warning level (the default) (4).</p>
<p><b>COAP_LOG_NOTICE</b></p>
<p>Notice level (5).</p>
<p><b>COAP_LOG_INFO</b></p>
<p>Information level (6).</p>
<p><b>COAP_LOG_DEBUG</b></p>
<p>Debug level (7).</p>
<p>With additional level:</p>
<p><b>COAP_LOG_OSCORE</b></p>
<p>Debug OSCORE information (8).</p>
<p><b>NOTE:</b> The maximum logging level in the libcoap library may have been updated by the use of <i>./configure --enable-max-logging-level=X</i> (where X is 0 to 8 inclusive) which may disable some of the higher logging levels to save code space.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_log()</b></p>
<p>The <b>coap_log</b>() function is used to log information at the appropriate <i>level</i>. The rest of the parameters follow the standard <b>printf</b>() function format. Where possible, the coap_log_*() functions should be used instead.</p>
<p><b>Function: coap_log_emerg()</b></p>
<p>The <b>coap_log_emerg</b>() function provides a wrapper to the <b>coap_log</b>() function with <i>level</i> set to COAP_LOG_EMERG. The parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_log_alert()</b></p>
<p>The <b>coap_log_alert</b>() function provides a wrapper to the <b>coap_log</b>() function with <i>level</i> set to COAP_LOG_ALERT. The parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_log_crit()</b></p>
<p>The <b>coap_log_crit</b>() function provides a wrapper to the <b>coap_log</b>() function with <i>level</i> set to COAP_LOG_CRIT. The parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_log_err()</b></p>
<p>The <b>coap_log_err</b>() function provides a wrapper to the <b>coap_log</b>() function with <i>level</i> set to COAP_LOG_ERR. The parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_log_warn()</b></p>
<p>The <b>coap_log_warn</b>() function provides a wrapper to the <b>coap_log</b>() function with <i>level</i> set to COAP_LOG_WARN. The parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_log_notice()</b></p>
<p>The <b>coap_log_notice</b>() function provides a wrapper to the <b>coap_log</b>() function with <i>level</i> set to COAP_LOG_NOTICE. The parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_log_info()</b></p>
<p>The <b>coap_log_info</b>() function provides a wrapper to the <b>coap_log</b>() function with <i>level</i> set to COAP_LOG_INFO. The parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_log_debug()</b></p>
<p>The <b>coap_log_debug</b>() function provides a wrapper to the <b>coap_log</b>() function with <i>level</i> set to COAP_LOG_DEBUG. The parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_log_oscore()</b></p>
<p>The <b>coap_log_oscore</b>() function provides a wrapper to the <b>coap_log</b>() function with <i>level</i> set to COAP_LOG_OSCORE. The parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_set_log_level()</b></p>
<p>The <b>coap_set_log_level</b>() function is used to set the current logging <i>level</i> for output by any subsequent <b>coap_log</b>() calls. Output is only logged if the <b>coap_log</b>() <i>level</i> definition is smaller than or equal to the current logging <i>level</i>.</p>
<p><b>Function: coap_get_log_level()</b></p>
<p>The <b>coap_get_log_level</b>() function is used to get the current logging level.</p>
<p><b>Function: coap_dtls_log()</b></p>
<p>The <b>coap_dtls_log</b>() function is used to log (D)TLS library information at the appropriate <i>level</i>. The rest of the parameters follow the standard <b>printf</b>() function format.</p>
<p><b>Function: coap_dtls_set_log_level()</b></p>
<p>The <b>coap_dtls_set_log_level</b>() function is used to set the current logging <i>level</i> for output by any subsequent <b>coap_dtls_log</b>() calls. Output is only logged if the <b>coap_dtls_log</b>() <i>level</i> definition is smaller than or equal to the current DTLS logging <i>level</i>.</p>
<p><b>Function: coap_dtls_get_log_level()</b></p>
<p>The <b>coap_dtls_get_log_level</b>() function is used to get the current logging level for the DTLS library.</p>
<p><b>Function: coap_set_log_handler()</b></p>
<p>The <b>coap_set_log_handler</b>()* function can be used to define an alternative logging handler for processing any logging messages. The logging handler prototype is defined as:</p>
 <pre>typedef void (*coap_log_handler_t) (coap_log_t level, const char *message);</pre> <p><b>Function: coap_log_level_desc()</b></p>
<p>The <b>coap_log_level_desc</b>()* function can be used to return a 4 character ascii description for the logging <i>level</i>.</p>
<p><b>Function: coap_package_name()</b></p>
<p>The <b>coap_package_name</b>() function returns the name of this library.</p>
<p><b>Function: coap_package_version()</b></p>
<p>The <b>coap_package_version</b>() function returns the version of this library.</p>
<p><b>Function: coap_package_build()</b></p>
<p>The <b>coap_package_build</b>() function returns the git information (as in &quot;git describe --tags&quot;) for the build of this library or version of this library if git is not used.</p>
<p><b>Function: coap_set_show_pdu_output()</b></p>
<p>The <b>coap_set_show_pdu_output</b>() function defines whether the output from <b>coap_show_pdu</b>() is to be either sent to stdout/stderr, or output using <b>coap_log</b>(). <i>use_fprintf</i> is set to 1 for stdout/stderr (the default), and <i>use_fprintf</i> is set to 0 for <b>coap_log</b>().</p>
<p><b>Function: coap_show_pdu()</b></p>
<p>The <b>coap_show_pdu</b>() function is used to decode the <i>pdu</i>, outputting as appropriate for logging <i>level</i>. Where the output goes is dependent on <b>coap_set_show_pdu_output</b>().</p>
<p><b>NOTE:</b> If <i>pdu</i> has not been associated with a CoAP session (i.e. not a received PDU or coap_send() not yet called), then the output assumes that this <i>pdu</i> is of type unreliable.</p>
<p><b>Function: coap_endpoint_str()</b></p>
<p>The <b>coap_endpoint_str</b>() function returns a description string of the <i>endpoint</i>.</p>
<p><b>Function: coap_session_str()</b></p>
<p>The <b>coap_session_str</b>() function is used to get a string containing the information about the <i>session</i>.</p>
<p><b>Function: coap_print_addr()</b></p>
<p>The <b>coap_print_addr</b>() function returns the length of the description string containing the IP address and port from <i>address</i>, updating <i>buffer</i> which has a maximum length <i>length</i>.</p>
<p><b>Function: coap_print_ip_addr()</b></p>
<p>The <b>coap_print_ip_addr</b>() function returns a description string of the IP address only for <i>address</i>. <i>buffer</i> is updated, which has a maximum length of <i>length</i>.</p> <h2>RETURN VALUES</h2>
<p><b>coap_package_name</b>(), <b>coap_package_version</b>() and <b>coap_package_build</b>() return the appropriate zero-terminated character string.</p>
<p><b>coap_get_log_level</b>() returns the current logging level.</p>
<p><b>coap_dtls_get_log_level</b>() returns the current logging level for the DTLS library specifics.</p>
<p><b>coap_log_level_desc</b>() returns a description string of the logging <i>level</i>.</p>
<p><b>coap_endpoint_str</b>() returns a description string of the <i>endpoint</i>.</p>
<p><b>coap_session_str</b>() returns a description string of the <i>session</i>.</p>
<p><b>coap_print_addr</b>() returns the length of <i>buffer</i> that has been updated with an ascii readable IP address and port for <i>address</i>.</p>
<p><b>coap_print_ip_addr</b>() returns a pointer to the ascii readable IP address only for <i>address</i>.</p> <h2>SEE ALSO</h2>
<p><b>coap_context</b>(3) and <b>coap_session</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>

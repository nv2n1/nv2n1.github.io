---
title: "coap_add_data_blocked_response(3)"
name: "coap_add_data_blocked_response"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_add_data_blocked_response/"
description: "coap_add_data_blocked_response – Setting up CoAP PDUs"
---

<p>coap_pdu_setup, coap_new_pdu, coap_pdu_init, coap_new_message_id, coap_session_init_token, coap_session_new_token, coap_add_token, coap_new_optlist, coap_insert_optlist, coap_delete_optlist, coap_encode_var_safe, coap_encode_var_safe8, coap_add_optlist_pdu, coap_add_option, coap_add_data, coap_add_data_blocked_response, coap_send, coap_path_into_optlist, coap_split_path, coap_query_into_optlist, coap_split_query, coap_pdu_set_mid, coap_pdu_set_code, coap_pdu_set_type - Setting up CoAP PDUs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_pdu_t *coap_new_pdu(coap_pdu_type_t type, coap_pdu_code_t code, coap_session_t *session);
coap_pdu_t *coap_pdu_init(coap_pdu_type_t type, coap_pdu_code_t code, coap_mid_t message_id, size_t max_size);
uint16_t coap_new_message_id(coap_session_t *session);
void coap_session_init_token(coap_session_t *session, size_t length, const uint8_t *token);
void coap_session_new_token(coap_session_t *session, size_t *length, uint8_t *token);
int coap_add_token(coap_pdu_t *pdu, size_t length, const uint8_t *data);
coap_optlist_t *coap_new_optlist(uint16_t number, size_t length, const uint8_t *data);
int coap_insert_optlist(coap_optlist_t **optlist_chain, coap_optlist_t *optlist);
void coap_delete_optlist(coap_optlist_t *optlist_chain);
unsigned int coap_encode_var_safe(uint8_t *buffer, size_t size, unsigned int value);
unsigned int coap_encode_var_safe8(uint8_t *buffer, size_t size, uint64_t value);
int coap_add_optlist_pdu(coap_pdu_t *pdu, coap_optlist_t **optlist_chain);
size_t coap_add_option(coap_pdu_t *pdu, uint16_t number, size_t length, const uint8_t *data);
int coap_add_data(coap_pdu_t *pdu, size_t length, const uint8_t *data);
void coap_add_data_blocked_response(const coap_pdu_t *request, coap_pdu_t *response, uint16_t media_type, int maxage, size_t length, const uint8_t *data);
coap_mid_t coap_send(coap_session_t *session, coap_pdu_t *pdu);
int coap_path_into_optlist(const uint8_t *path, size_t length, coap_option_num_t optnum, coap_optlist_t **optlist_chain);
int coap_split_path(const uint8_t *path, size_t length, uint8_t *buffer, size_t *buflen);
int coap_query_into_optlist(const uint8_t *path, size_t length, coap_option_num_t optnum, coap_optlist_t **optlist_chain);
int coap_split_query(const uint8_t *query, size_t length, uint8_t *buffer, size_t *buflen);
void coap_pdu_set_mid(coap_pdu_t *pdu, coap_mid_t mid);
void coap_pdu_set_code(coap_pdu_t *pdu, coap_pdu_code_t code);
void coap_pdu_set_type(coap_pdu_t *pdu, coap_pdu_type_t type);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>The CoAP PDU is of the form</p>
<p>--header--|--optional token--|--optional options--|--optional payload--</p>
<p>The terminology used is taken mainly from &quot;RFC7252 1.2. Terminology&quot;.</p>
<p>The PDU must be built in the correct order, from left to right. In particular, the options need to be added in the correct numerical option order as they are stored in the PDU using relative numeric offsets from the previous option number.</p>
<p>There are option list functions available where options can be added to a chained list of options and then the chain list is sorted and then be added to the PDU.</p>
<p>Typically for clients, when creating a request, the PDU needs to be created before filling it with the appropriate information.</p>
<p>Typically with a server, the response PDU, with the optional token already added in, will already be created before the response handler is called, and the response PDU will need to be updated as appropriate starting with the optional options. Note that updating the response pdu’s code variable will cause the response pdu to get transmitted. If code does not get updated, and the PDU is of type CONFIRMABLE, then the response PDU is transmitted as an empty ACK packet. The response pdu is always freed off by the underlying library.</p>
<p>For handling situations where the data to be transmitted does not fit into a single packet, see <b>coap_block</b>(3).</p> <h2>PDU CREATE AND HEADER FUNCTIONS</h2>
<p><b>Function: coap_new_pdu()</b></p>
<p>The <b>coap_new_pdu</b>() function returns a newly created PDU of type <i>coap_pdu_t</i>.</p>
<p>The <i>type</i> is one of the following</p>
 <pre>COAP_MESSAGE_CON Set the _PDU_ to be of type confirmable.
COAP_MESSAGE_NON Set the _PDU_ to be of type non-confirmable.
COAP_MESSAGE_ACK Set the _PDU_ to be of type acknowledge (for internal use).
COAP_MESSAGE_RST Set the _PDU_ to be of type reset.</pre> <p>The <i>code</i> is one of the following</p>
 <pre>COAP_EMPTY_CODE                               0.00
COAP_REQUEST_CODE_GET                         0.01
COAP_REQUEST_CODE_POST                        0.02
COAP_REQUEST_CODE_PUT                         0.03
COAP_REQUEST_CODE_DELETE                      0.04
COAP_REQUEST_CODE_FETCH                       0.05
COAP_REQUEST_CODE_PATCH                       0.06
COAP_REQUEST_CODE_IPATCH                      0.07
COAP_RESPONSE_CODE_OK                         2.00
COAP_RESPONSE_CODE_CREATED                    2.01
COAP_RESPONSE_CODE_DELETED                    2.02
COAP_RESPONSE_CODE_VALID                      2.03
COAP_RESPONSE_CODE_CHANGED                    2.04
COAP_RESPONSE_CODE_CONTENT                    2.05
COAP_RESPONSE_CODE_CONTINUE                   2.31
COAP_RESPONSE_CODE_BAD_REQUEST                4.00
COAP_RESPONSE_CODE_UNAUTHORIZED               4.01
COAP_RESPONSE_CODE_BAD_OPTION                 4.02
COAP_RESPONSE_CODE_FORBIDDEN                  4.03
COAP_RESPONSE_CODE_NOT_FOUND                  4.04
COAP_RESPONSE_CODE_NOT_ALLOWED                4.05
COAP_RESPONSE_CODE_NOT_ACCEPTABLE             4.06
COAP_RESPONSE_CODE_INCOMPLETE                 4.08
COAP_RESPONSE_CODE_CONFLICT                   4.09
COAP_RESPONSE_CODE_PRECONDITION_FAILED        4.12
COAP_RESPONSE_CODE_REQUEST_TOO_LARGE          4.13
COAP_RESPONSE_CODE_UNSUPPORTED_CONTENT_FORMAT 4.15
COAP_RESPONSE_CODE_UNPROCESSABLE              4.22
COAP_RESPONSE_CODE_TOO_MANY_REQUESTS          4.29
COAP_RESPONSE_CODE_INTERNAL_ERROR             5.00
COAP_RESPONSE_CODE_NOT_IMPLEMENTED            5.01
COAP_RESPONSE_CODE_BAD_GATEWAY                5.02
COAP_RESPONSE_CODE_SERVICE_UNAVAILABLE        5.03
COAP_RESPONSE_CODE_GATEWAY_TIMEOUT            5.04
COAP_RESPONSE_CODE_PROXYING_NOT_SUPPORTED     5.05
COAP_RESPONSE_CODE_HOP_LIMIT_REACHED          5.08
COAP_SIGNALING_CODE_CSM                       7.01
COAP_SIGNALING_CODE_PING                      7.02
COAP_SIGNALING_CODE_PONG                      7.03
COAP_SIGNALING_CODE_RELEASE                   7.04
COAP_SIGNALING_CODE_ABORT                     7.05</pre> <p>and <i>session</i> is used to set up other default values.</p>
<p><b>Function: coap_pdu_init()</b></p>
<p>The <b>coap_pdu_init</b>() function does the same work as <b>coap_new_pdu</b>() but gives the additional ability to define the default values for <i>message_id</i> and <i>max_size</i> that <b>coap_new_pdu</b>() creates.</p>
<p>The <i>message_id</i> must be unique per request (which is not the same as the token), and must not be reused within EXCHANGE_LIFETIME (usually 247 seconds). To automate this, the function <b>coap_new_message_id</b>(<i>session</i>) should be called.</p>
<p>At the CoAP protocol level, requests and responses are matched by <i>message_id</i> which is why it needs to be unique. At the application level, for &quot;separate&quot; responses, the initial empty ACK response matches the <i>message_id</i> of the request (handled by libcoap) but the actual response has the same token as the request and this must be used for the match. For &quot;piggybacked&quot; responses the token must still be used as the valid match for request and response. and the <i>message_id</i> just happens to match (but unsafe in case the server is sending back a &quot;separate&quot; response).</p>
<p>The <i>max_size</i> parameter defines the maximum size of a <i>PDU</i> and is usually determined by calling <b>coap_session_max_pdu_size</b>(session);</p>
<p><b>Function: coap_new_message_id()</b></p>
<p>The <b>coap_new_message_id</b>() function returns the next message id to use for sending a new request message.</p>
<p><b>NOTE:</b> For reliable messages RFC8323, this will always return 0.</p>
<p><b>Function: coap_pdu_set_mid()</b></p>
<p>The <b>coap_pdu_set_mid</b>() function is used to set the message id <i>mid</i> in the PDU <i>pdu</i>.</p>
<p><b>Function: coap_pdu_set_code()</b></p>
<p>The <b>coap_pdu_set_code</b>() function is used to set the code <i>code</i> in the PDU <i>pdu</i>.</p>
<p><b>Function: coap_pdu_set_type()</b></p>
<p>The <b>coap_pdu_set_type</b>() function is used to set the <i>type</i> of the PDU <i>pdu</i>.</p>
<p><b>NOTE:</b> A PDU does not need to be created by the server application to send back a response. The libcoap server logic creates the initial PDU with COAP_EMPTY_CODE, appropriate message_id, matching token and potentially some other options before calling the appropriate request handler (See <b>coap_register_request_handler</b>(3)).</p> <h2>PDU TOKEN FUNCTIONS</h2>
<p><b>Function: coap_session_init_token()</b></p>
<p>The <b>coap_session_init_token</b>() function is used to initialize the starting <i>token</i> of <i>length</i> for the <i>session</i>.</p>
<p><b>NOTE:</b> this only takes the first 8 bytes of the token if extended tokens are being used (RFC8974).</p>
<p><b>Function: coap_session_new_token()</b></p>
<p>The <b>coap_session_new_token</b>() function is used to obtain the next available <i>token</i> of <i>length</i> for the <i>session</i>. Note that the same token must be used for doing an observe cancellation that was used for doing the observe registration. Otherwise tokens should be unique for each request/response so that they can be correctly matched.</p>
<p><b>NOTE:</b> Only a token of up to 8 bytes is returned.</p>
<p><b>Function: coap_add_token()</b></p>
<p>The <b>coap_add_token</b>() function adds in the specified token’s <i>data</i> of length <i>length</i> to the PDU <i>pdu</i>. The maximum (but impractical due to PDU sizes) length of the token is 65804 bytes. If anything more than 8, the remote peer needs to support extended tokens for this to work. Adding the token must be done before any options or data are added. This function must only be called once per <i>pdu</i>, and must not be called in the appropriate request handler as the token has already been added into the skeletal response PDU.</p>
<p>If a token is not added, then the token in the PDU is zero length, but still a valid token which is used for matching. The exception is an empty ACK packet.</p>
<p><b>NOTE:</b> The token provided by the client application may not be the same as used internally by libcoap - for example when doing data transmission where the body of data is spread over multiple payloads (see <b>coap_block</b>(3)). However, when the data transfers complete, the application will receive the corrected token in the response PDU.</p> <h2>PDU OPTIONS FUNCTIONS</h2>
<p>The following is the current list of options with their numeric value</p>
 <pre>/*
 * The C, U, and N flags indicate the properties
 * Critical, Unsafe, and NoCacheKey, respectively.
 * If U is set, then N has no meaning as per
 * https://rfc-editor.org/rfc/rfc7252#section-5.10
 * and is set to a -.
 * Separately, R is for the options that can be repeated
 *
 * The least significant byte of the option is set as followed
 * as per https://rfc-editor.org/rfc/rfc7252#section-5.4.6
 *
 *   0   1   2   3   4   5   6   7
 * --+---+---+---+---+---+---+---+
 *           | NoCacheKey| U | C |
 * --+---+---+---+---+---+---+---+
 *
 * https://rfc-editor.org/rfc/rfc8613#section-4 goes on to define E, I and U
 * properties Encrypted and Integrity Protected, Integrity Protected Only and
 * Unprotected respectively.  Integrity Protected Only is not currently used.
 *
 * An Option is tagged with CUNREIU with any of the letters replaced with _ if
 * not set, or - for N if U is set (see above) for aiding understanding of the
 * Option.
 */
COAP_OPTION_IF_MATCH        1 /* C__RE__, opaque,    0-8 B, RFC7252 */
COAP_OPTION_URI_HOST        3 /* CU-___U, String,  1-255 B, RFC7252 */
COAP_OPTION_ETAG            4 /* ___RE__, opaque,    1-8 B, RFC7252 */
COAP_OPTION_IF_NONE_MATCH   5 /* C___E__, empty,       0 B, RFC7252 */
COAP_OPTION_OBSERVE         6 /* _U-_E_U, empty/uint,  0 B/0-3 B, RFC7641 */
COAP_OPTION_URI_PORT        7 /* CU-___U, uint,      0-2 B, RFC7252 */
COAP_OPTION_LOCATION_PATH   8 /* ___RE__, String,  0-255 B, RFC7252 */
COAP_OPTION_OSCORE          9 /* C_____U, *,       0-255 B, RFC8613 */
COAP_OPTION_URI_PATH       11 /* CU-RE__, String,  0-255 B, RFC7252 */
COAP_OPTION_CONTENT_FORMAT 12 /* ____E__, uint,      0-2 B, RFC7252 */
/* COAP_OPTION_MAXAGE default 60 seconds if not set */
COAP_OPTION_MAXAGE         14 /* _U-_E_U, uint,      0-4 B, RFC7252 */
COAP_OPTION_URI_QUERY      15 /* CU-RE__, String,  1-255 B, RFC7252 */
COAP_OPTION_HOP_LIMIT      16 /* ______U, uint,        1 B, RFC8768 */
COAP_OPTION_ACCEPT         17 /* C___E__, uint,      0-2 B, RFC7252 */
COAP_OPTION_Q_BLOCK1       19 /* CU__E_U, uint,      0-3 B, RFC8177 */
COAP_OPTION_LOCATION_QUERY 20 /* ___RE__, String,  0-255 B, RFC7252 */
COAP_OPTION_BLOCK2         23 /* CU-_E_U, uint,      0-3 B, RFC7959 */
COAP_OPTION_BLOCK1         27 /* CU-_E_U, uint,      0-3 B, RFC7959 */
COAP_OPTION_SIZE2          28 /* __N_E_U, uint,      0-4 B, RFC7959 */
COAP_OPTION_Q_BLOCK2       31 /* CU_RE_U, uint,      0-3 B, RFC9177 */
COAP_OPTION_PROXY_URI      35 /* CU-___U, String, 1-1034 B, RFC7252 */
COAP_OPTION_PROXY_SCHEME   39 /* CU-___U, String,  1-255 B, RFC7252 */
COAP_OPTION_SIZE1          60 /* __N_E_U, uint,      0-4 B, RFC7252 */
COAP_OPTION_ECHO          252 /* _N__E_U, opaque,   0-40 B, RFC9175 */
COAP_OPTION_NORESPONSE    258 /* _U-_E_U, uint,      0-1 B, RFC7967 */
COAP_OPTION_RTAG          292 /* ___RE_U, opaque,    0-8 B, RFC9175 */</pre> <p>See FURTHER INFORMATION as to how to get the latest list.</p>
<p><b>Function: coap_new_optlist()</b></p>
<p>The <b>coap_new_optlist</b>() function returns a newly created <i>optlist</i> entry of type <i>coap_optlist_t</i>*. The <i>number</i> specifies which CoAP option is to be used, and is one of the COAP_OPTION_* definitions. The <i>length</i> is the length of the data of the option, and <i>data</i> points to the content of the option.</p>
<p><b>NOTE:</b> Where possible, the option data needs to be stripped of leading zeros (big endian) to reduce the amount of data needed in the PDU, as well as in some cases the maximum data size of an option can be exceeded if not stripped and hence be illegal. This is done by using <b>coap_encode_var_safe</b>() or <b>coap_encode_var_safe8</b>().</p>
<p><b>Function: coap_insert_optlist()</b></p>
<p>The <b>coap_insert_optlist</b>() function adds the <i>optlist</i> entry onto the end of the <i>optlist_chain</i>. The initial <i>optlist_chain</i> entry needs to be set to NULL before this function is first called. The <b>coap_delete_optlist</b>() function has to be called to free off all the <i>optlist_chain</i> entries.</p>
<p><b>Function: coap_delete_optlist()</b></p>
<p>The <b>coap_delete_optlist</b>() function deletes and frees off all the optlist entries in the <i>optlist_chain</i>.</p>
<p><b>Function: coap_add_optlist_pdu()</b></p>
<p>The <b>coap_add_optlist_pdu</b>() function sorts all of the entries in <i>optlist_chain</i> into ascending option numeric order and adds all the entries to the <i>pdu</i>. This function does not free off the entries in <i>optlist_chain</i>. This function must be called after adding any token and before adding in the payload data.</p>
<p><b>Function: coap_add_option()</b></p>
<p>The <b>coap_add_option</b>() function adds in the specified option of type <i>number</i> with <i>data</i> of length <i>length</i> to the PDU <i>pdu</i>. It is important that options are added to the <i>pdu</i> with <i>number</i> either being the same or greater than the previous option <i>number</i> that was added.</p>
<p><b>NOTE:</b> Where possible, the option data needs to be stripped of leading zeros (big endian) to reduce the amount of data needed in the PDU, as well as in some cases the maximum data size of an option can be exceeded if not stripped and hence be illegal. This is done by using <b>coap_encode_var_safe</b>() or <b>coap_encode_var_safe8</b>().</p>
<p><b>Function: coap_encode_var_safe()</b></p>
<p>The <b>coap_encode_var_safe</b>() function encodes <i>value</i> into <i>buffer</i> which has a size of <i>size</i> in bytes. Normally, the <i>buffer</i> size should be at least the sizeof(int) bytes unless you definitely know less space is required.</p>
<p><b>Function: coap_encode_var_safe8()</b></p>
<p>The <b>coap_encode_var_safe8</b>() function encodes 8 byte <i>value</i> into <i>buffer</i> which has a size of <i>size</i> in bytes. Normally, the <i>buffer</i> size should be at least 8 bytes unless you definitely know less space is required.</p>
<p><b>Function: coap_path_into_optlist()</b></p>
<p>The <b>coap_path_into_optlist</b>() function splits up <i>path</i> of length <i>length</i> into <i>/</i> separated segments and then appends the <i>optnum</i> option for each segment to <i>optlist_chain</i>. <i>optlist_chain</i> can contain previous optlist entries or the parent has to be initialized to NULL. Any segment that is just &quot;.&quot; is not appended. Any segment that is just &quot;..&quot; causes the previous segment (if just added by <b>coap_path_into_optlist</b>()) to be removed from <i>optlist_chain</i>. Any %&lt;hex&gt;&lt;hex&gt; definitions are replaced by the actual byte. <i>optnum</i> should be one of COAP_OPTION_URI_PATH or COAP_OPTION_LOCATION_PATH.</p>
<p><b>Function: coap_split_path()</b></p>
<p>The <b>coap_split_path</b>() function splits up <i>path</i> of length <i>length</i> into <i>/</i> separated segments and places the result in <i>buffer</i> which has a size of <i>buflen</i> with a dummy option separating each path segment. <i>buflen</i> needs to be preset with the size of <i>buffer</i> before the function call, and then <i>buflen</i> is updated with the actual size of <i>buffer</i> used. <i>buflen</i> needs to be at least <i>length</i> with an extra 2 bytes per segment to handle long segments. Any segment that is just &quot;.&quot; is not appended. Any segment that is just &quot;..&quot; causes the previous segment (if any) to be removed from <i>buffer</i>. Any %&lt;hex&gt;&lt;hex&gt; definitions are replaced by the actual byte. The return value indicates the number of components that individual COAP_OPTION_URI_PATH (or COAP_OPTION_LOCATION_PATH) options need to be created for.</p>
<p>Note: For simplicity, use <b>coap_path_into_optlist</b>() instead.</p>
<p><b>Function: coap_query_into_optlist()</b></p>
<p>The <b>coap_query_into_optlist</b>() function splits up <i>query</i> of length <i>length</i> into <i>&amp;</i> separated segments and then appends the <i>optnum</i> option for each segment to <i>optlist_chain</i>. <i>optlist_chain</i> can contain previous optlist entries or the parent has to be initialized to NULL. <i>optnum</i> should be one of COAP_OPTION_URI_QUERY or COAP_OPTION_LOCATION_QUERY.</p>
<p><b>Function: coap_split_query()</b></p>
<p>The <b>coap_split_query</b>() function splits up <i>query</i> of length <i>length</i> into <i>&amp;</i> separated segments and places the result in <i>buffer</i> which has a size of <i>buflen</i> with a dummy option separating each query segment. <i>buflen</i> needs to be preset with the size of <i>buffer</i> before the function call, and then <i>buflen</i> is updated with the actual size of <i>buffer</i> used. <i>buflen</i> needs to be at least <i>length</i> with an extra 2 bytes per segment to handle long segments. The return value indicates the number of components that individual COAP_OPTION_URI_QUERY (or COAP_OPTION_LOCATION_QUERY) options need to be created for.</p>
<p>Note: For simplicity, use <b>coap_query_into_optlist</b>() instead.</p> <h2>PDU OPTIONS - LIBCOAP HANDLING</h2>
<p>Most of the options are under the control of the applications, but the following are primarily used internally by libcoap.</p>
<p><b>COAP_OPTION_BLOCK1</b> and <b>COAP_OPTION_BLOCK2</b></p>
<p>These Block options are used when a large body needs to be split up into multiple payloads. Following the introduction of <b>coap_context_set_block_mode</b>(3), libcoap can internally handle the setting of these options (see <b>coap_block</b>(3)). Applications can continue to include these options to set hint block size values.</p>
<p>It is recommended that <b>coap_context_set_block_mode(context, COAP_BLOCK_USE_LIBCOAP|COAP_BLOCK_SINGLE_BODY)</b> is used to reduce the programming requirements for block handling within the applications.</p>
<p><b>COAP_OPTION_ECHO</b></p>
<p>This option can be set by the server application to indicate that the state of the client’s freshness is confirmed. The libcoap client logic will detect the use of the Echo option by the server and reflect back the Echo value in the next request without involving the client application. The opaque option Echo may be seen by the client application.</p>
<p><b>COAP_OPTION_ETAG</b></p>
<p>This option is normally set by the server libcoap logic when sending back multiple payloads so that the (libcoap logic) client can re-assemble the correct body.</p>
<p><b>COAP_OPTION_HOP_LIMIT</b></p>
<p>When using proxy logic, the value of the Hop-Limit option is decremented by one for each proxy hop. If the count decrements to zero, then a 5.08 (Hop Limit Reached) error code is returned to the sender. The initial count is 16, unless the client application sets its own limit using the Hop-Limit option.</p>
<p><b>COAP_OPTION_RTAG</b></p>
<p>This option is set by the libcoap client logic when transmitting multiple bodies with multiple payloads so that the (libcoap logic) server can differentiate and re-assemble the correct body.</p>
<p><b>COAP_OPTION_SIZE1</b> and <b>COAP_OPTION_SIZE2</b></p>
<p>These options are added by the libcoap logic to provide a size (Size1 by libcoap client logic, Size2 by libcoap server logic) indication to the recipient of the size of the large body that is to be transferred. See <b>coap_block</b>(3).</p>
<p><b>COAP_OPTION_OSCORE</b></p>
<p>This option is used during OSCORE enabled communications. It should not be set by any application, but is used internally. See <b>coap_oscore</b>(3) for further information on how to set up OSCORE.</p> <h2>PDU PAYLOAD FUNCTIONS</h2>
<p><b>Function: coap_add_data()</b></p>
<p>The <b>coap_add_data</b>() function adds in the specified payload <i>data</i> of length <i>length</i> to the PDU <i>pdu</i>. Adding the payload data must be done after any token or options are added. This function must only be called once per <i>pdu</i>.</p>
<p><b>Function: coap_add_data_blocked_response()</b></p>
<p>The <b>coap_add_data_blocked_response</b>() function adds in the appropriate part of the payload <i>data</i> of length <i>length</i> to the PDU <i>pdu</i>. It should be used as a direct replacement for <b>coap_add_data</b>() if it is possible that the data will not fit into a single pdu. It also adds in the appropriate CoAP options to handle Block-Wise transfer. This function is usually used for a server’s GET / FETCH response. The <i>request</i> and <i>response</i> are the same parameters for the registered GET / FETCH resource handler. The <i>media_type</i> is for the format of the <i>data</i> and <i>maxage</i> defines the lifetime of the response. If set to -1, then the Max-Age option does not get included. This function must only be called once per <i>pdu</i>. It is the responsibility of the client to recognize that it has only received a part of the data and request the next block (with the appropriate Block options) from the server. Returning the next requested block is handled by this function.</p>
<p><b>NOTE:</b> This function has been superseded by <b>coap_add_data_large_response</b>(). See <b>coap_block</b>(3).</p> <h2>PDU TRANSMIT FUNCTIONS</h2>
<p><b>Function: coap_send()</b></p>
<p>The <b>coap_send</b>() function is used to initiate the transmission of the <i>pdu</i> associated with the <i>session</i>. The caller must not access or delete <i>pdu</i> after calling <b>coap_send</b>() - even if there is a return error.</p>
<p><b>NOTE:</b> For request handlers, returning from the request handler will cause the response PDU to be transmitted as appropriate and there is no need to call <b>coap_send</b>() to do this.</p> <h2>RETURN VALUES</h2>
<p><b>coap_new_pdu</b>() and <b>coap_pdu_init</b>() return a newly created <i>PDU</i> or NULL if there is a malloc or parameter failure.</p>
<p><b>coap_new_optlist</b>() returns a newly created <i>optlist</i> or NULL if there is a malloc failure.</p>
<p><b>coap_add_token</b>(), <b>coap_insert_optlist</b>(), <b>coap_add_optlist_pdu</b>() and <b>coap_add_data</b>() return 0 on failure, 1 on success.</p>
<p><b>coap_encode_var_safe</b>() returns either the length of bytes encoded (which can be 0 when encoding 0) or 0 on failure.</p>
<p><b>coap_encode_var_safe8</b>() returns either the length of bytes encoded (which can be 0 when encoding 0) or 0 on failure.</p>
<p><b>coap_add_option</b>() returns the size of option added, or 0 on failure.</p>
<p><b>coap_send</b>() returns the CoAP message ID on success or COAP_INVALID_MID on failure.</p>
<p><b>coap_path_into_optlist</b>() and <b>coap_query_into_optlist</b>() return 1 on success or 0 on failure.</p>
<p><b>coap_split_path</b>() and <b>coap_split_query</b>() return the number of components found.</p>
<p><b>coap_new_message_id</b>() returns the next CoAP message ID to use.</p> <h2>EXAMPLES</h2>
<p><b>Setup PDU and Transmit</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
static int
build_send_pdu(coap_context_t *context, coap_session_t *session,
               uint8_t msgtype, uint8_t request_code, const char *path,
               const char *query, unsigned char *data, size_t length,
               int observe) {
  coap_pdu_t *pdu;
  uint8_t buf[8];
  size_t buflen;
  coap_optlist_t *optlist_chain = NULL;
  /* Remove (void) definition if variable is used */
  (void)context;
  /* Create the pdu with the appropriate options */
  pdu = coap_pdu_init(msgtype, request_code, coap_new_message_id(session),
                      coap_session_max_pdu_size(session));
  if (!pdu)
    return 0;
  /*
   * Create unique token for this request for handling unsolicited /
   * delayed responses
   */
  coap_session_new_token(session, &amp;buflen, buf);
  if (!coap_add_token(pdu, buflen, buf)) {
    coap_log_debug(&quot;cannot add token to request\n&quot;);
    goto error;
  }
  if (path) {
    /* Add in the Uri-Path options */
    if (!coap_path_into_optlist((const uint8_t *)path, strlen(path),
                                COAP_OPTION_URI_PATH, &amp;optlist_chain))
      goto error;
  }
  if (query) {
    /* Add in the Uri-Query options */
    if (!coap_query_into_optlist((const uint8_t *)query, strlen(query),
                                 COAP_OPTION_URI_QUERY, &amp;optlist_chain))
      goto error;
  }
  if (request_code == COAP_REQUEST_GET &amp;&amp; observe) {
    /* Indicate that we want to observe this resource */
    if (!coap_insert_optlist(&amp;optlist_chain,
                             coap_new_optlist(COAP_OPTION_OBSERVE,
                                              coap_encode_var_safe(buf, sizeof(buf),
                                                  COAP_OBSERVE_ESTABLISH), buf)
                            ))
      goto error;
  }
  /* ... Other code / options etc. ... */
  /* Add in all the options (after internal sorting) to the pdu */
  if (!coap_add_optlist_pdu(pdu, &amp;optlist_chain))
    goto error;
  if (data &amp;&amp; length) {
    /* Add in the specified data */
    if (!coap_add_data(pdu, length, data))
      goto error;
  }
  if (coap_send(session, pdu) == COAP_INVALID_MID)
    goto error;
  return 1;
error:
  if (pdu)
    coap_delete_pdu(pdu);
  return 0;
}</pre> <p><b>Resource Request Handler Response PDU Update</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;stdio.h&gt;
static void
hnd_get_time(coap_resource_t *resource, coap_session_t *session,
             const coap_pdu_t *request, const coap_string_t *query,
             coap_pdu_t *response) {
  unsigned char buf[40];
  size_t len;
  time_t now;
  /* ... Additional analysis code for resource, request pdu etc.  ... */
  /* After analysis, generate a suitable response */
  now = time(NULL);
  if (query != NULL &amp;&amp; coap_string_equal(query, coap_make_str_const(&quot;secs&quot;))) {
    /* Output secs since Jan 1 1970 */
    len = snprintf((char *)buf, sizeof(buf), &quot;%lu&quot;, now);
  } else {
    /* Output human-readable time */
    struct tm *tmp;
    tmp = gmtime(&amp;now);
    if (!tmp) {
      /* If 'now' is not valid */
      coap_pdu_set_code(response, COAP_RESPONSE_CODE_NOT_FOUND);
      return;
    }
    len = strftime((char *)buf, sizeof(buf), &quot;%b %d %H:%M:%S&quot;, tmp);
  }
  coap_pdu_set_code(response, COAP_RESPONSE_CODE_CONTENT);
  /*
   * Invoke coap_add_data_large_response() to do all the hard work.
   *
   * Define the format - COAP_MEDIATYPE_TEXT_PLAIN - to add in
   * Define how long this response is valid for (secs) - 1 - to add in.
   * Etag Option added internally with unique value as param set to 0
   *
   * Observe Option added internally if needed within the function
   * Block2 Option added internally if output too large
   * Size2 Option added internally
   */
  coap_add_data_large_response(resource, session, request, response,
                               query, COAP_MEDIATYPE_TEXT_PLAIN, 1, 0,
                               len,
                               buf, NULL, NULL);
  /*
   * Returning from the request handler will cause the response to be
   * sent off (assuming coap_pdu_set_code() has been called), unless
   * the response is confirmable and the code is COAP_EMPTY_CODE which
   * will cause an empty ACK packet to be returned).
   */
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_block</b>(3), <b>coap_observe</b>(3), <b>coap_oscore</b>(3), <b>coap_pdu_access</b>(3) and <b>coap_resource</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC7959: Block-Wise Transfers in the Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8613: Object Security for Constrained RESTful Environments (OSCORE)&quot;</p>
<p>&quot;RFC8974: Extended Tokens and Stateless Clients in the Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p>
<p>See https://www.iana.org/assignments/core-parameters/core-parameters.xhtml#option-numbers for the current set of defined CoAP Options.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>

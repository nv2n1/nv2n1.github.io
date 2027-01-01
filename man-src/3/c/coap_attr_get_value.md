---
title: "coap_attr_get_value(3)"
name: "coap_attr_get_value"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_attr_get_value/"
description: "coap_attribute, coap_add_attr, coap_find_attr, coap_attr_get_value – Work with CoAP attributes"
---

<p>coap_attribute, coap_add_attr, coap_find_attr, coap_attr_get_value – Work with CoAP attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_attr_t *coap_add_attr(coap_resource_t *resource, coap_str_const_t *name, coap_str_const_t *value, int flags);
coap_attr_t *coap_find_attr(coap_resource_t *resource, coap_str_const_t *name);
coap_str_const_t *coap_attr_get_value(coap_attr_t *attribute);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>CoAP Resources on a CoAP Server need to be created, updated etc. The URI in the request packet defines the resource to work with, with possibly the Query referring to a sub-resource.</p>
<p>When resources are configured on the CoAP server, the URI to match against is specified. Callback Handlers are then added to the resource to handle the different request methods.</p>
<p>Adding Attributes allows textual information to be added to the resource which can then be reported back to any client doing a Resource Discovery using a &quot;GET /.well-known/core&quot; request with an optional query. See &quot;RFC6690 5. Examples&quot; for some examples of resource discovery usage. Common attribute names are rt, if, sz, ct, obs, rel, anchor, rev, hreflang, media, title and type. href cannot be an attribute name.</p>
<p>Attributes are automatically deleted when a Resource is deleted.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_add_attr()</b></p>
<p>The <b>coap_add_attr</b>() function registers a new attribute called <i>name</i> for the <i>resource</i>. The value of the attribute is <i>value</i> which can be NULL.</p>
<p><i>flags</i> can be zero or more of the following or’d together, which, if set, defines what is to be internally freed off when the attribute is deleted with <b>coap_delete_resource</b>().</p>
<table> <tr> <td style="vertical-align: top;"><b>COAP_ATTR_FLAGS_RELEASE_NAME</b></td> <td style="vertical-align: top;">Free off <i>name</i> when attribute is deleted with <b>coap_delete_resource</b>().</td> </tr> <tr> <td style="vertical-align: top;"><b>COAP_ATTR_FLAGS_RELEASE_VALUE</b></td> <td style="vertical-align: top;">Free off <i>value</i> when attribute is deleted with <b>coap_delete_resource</b>().</td> </tr>
</table>

<p><b>Function: coap_find_attr()</b></p>
<p>The <b>coap_find_attr</b>() function returns the attribute with the <i>name</i>, if found, associated with <i>resource</i>.</p>
<p><b>Function: coap_attr_get_value()</b></p>
<p>The <b>coap_attr_get_value</b>() function returns the <i>value</i> associated with the specified <i>attribute</i>.</p> <h2>RETURN VALUES</h2>
<p><b>coap_add_attr</b>() returns a pointer to the attribute that was created or NULL if there is a malloc failure.</p>
<p><b>coap_find_attr</b>() returns a pointer to the first matching attribute or NULL if the <i>name</i> was not found.</p>
<p><b>coap_attr_get_value</b>() returns a pointer to the value held within the attribute. The pointer can be NULL if the <i>value</i> id NULL, or NULL if <i>attribute</i> does not exist.</p> <h2>EXAMPLE</h2>
<p><b>Initialize Resources</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
void hnd_get_index(coap_resource_t *resource, coap_session_t *session,
                   const coap_pdu_t *request,
                   const coap_string_t *query,
                   coap_pdu_t *response);
void hnd_get_time(coap_resource_t *resource, coap_session_t *session,
                  const coap_pdu_t *request,
                  const coap_string_t *query,
                  coap_pdu_t *response);
void hnd_put_time(coap_resource_t *resource, coap_session_t *session,
                  const coap_pdu_t *request,
                  const coap_string_t *query,
                  coap_pdu_t *response);
void hnd_delete_time(coap_resource_t *resource, coap_session_t *session,
                     const coap_pdu_t *request,
                     const coap_string_t *query,
                     coap_pdu_t *response);
static void
init_resources(coap_context_t *ctx) {
  coap_resource_t *r;
  /* Create a resource to return general information */
  r = coap_resource_init(NULL, 0);
  coap_register_request_handler(r, COAP_REQUEST_GET, hnd_get_index);
  /* Document resource for '.well-known/core' request */
  coap_add_attr(r, coap_make_str_const(&quot;ct&quot;), coap_make_str_const(&quot;0&quot;), 0);
  coap_add_attr(r, coap_make_str_const(&quot;title&quot;),
                coap_make_str_const(&quot;\&quot;General Info\&quot;&quot;), 0);
  coap_add_resource(ctx, r);
  /* Create a resource to return return or update time */
  r = coap_resource_init(coap_make_str_const(&quot;time&quot;),
                         COAP_RESOURCE_FLAGS_NOTIFY_CON);
  coap_resource_set_get_observable(r, 1);
  coap_register_request_handler(r, COAP_REQUEST_GET, hnd_get_time);
  coap_register_request_handler(r, COAP_REQUEST_PUT, hnd_put_time);
  coap_register_request_handler(r, COAP_REQUEST_DELETE, hnd_delete_time);
  /* Document resource for 'time' request */
  coap_add_attr(r, coap_make_str_const(&quot;ct&quot;), coap_make_str_const(&quot;0&quot;), 0);
  coap_add_attr(r, coap_make_str_const(&quot;title&quot;),
                coap_make_str_const(&quot;\&quot;Internal Clock\&quot;&quot;), 0);
  coap_add_attr(r, coap_make_str_const(&quot;rt&quot;), coap_make_str_const(&quot;\&quot;secs\&quot;&quot;),
                0);
  coap_add_attr(r, coap_make_str_const(&quot;if&quot;), coap_make_str_const(&quot;\&quot;clock\&quot;&quot;),
                0);
  coap_add_resource(ctx, r);
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_resource</b>(3) and <b>coap_handler</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC6690: Constrained RESTful Environments (CoRE) Link Format&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>

---
title: "sasl_auxprop(3)"
name: "sasl_auxprop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_auxprop/"
description: "sasl_auxprop – Cyrus SASL documentation"
---

<p>sasl_auxprop – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/prop.h&gt;
struct propctx *prop_new(unsigned estimate)
int prop_dup(struct propctx *src_ctx,
             struct propctx *dst_ctx)
int prop_request(struct propctx *ctx,
                 const char **names)
const struct propval *prop_get(struct propctx *ctx)
int prop_getnames(struct propctx *ctx, const char **names,
                  struct propval *vals)
void prop_clear(struct propctx *ctx, int requests)
void prop_erase(struct propctx *ctx, const char *name)
void prop_dispose(struct propctx **ctx)
int prop_format(struct propctx *ctx, const char *sep, int seplen,
                char *outbuf, unsigned outmax, unsigned *outlen)
int prop_set(struct propctx *ctx, const char *name,
             const char *value, int vallen)
int prop_setvals(struct propctx *ctx, const char *name,
                 const char **values)</code></pre><h2>DESCRIPTION</h2>
<p>SASL auxiliary properties are used to obtain properties from external sources during the authentication process. For example, a mechanism might need to query an LDAP server to obtain the authentication secret. The application probably needs other information from there as well, such as home directory or UID. The auxiliary property interface allows the two to cooperate, and only results in a single query against the LDAP server (or other property sources).</p>
<p>Property lookups take place directly after user canonicalization occurs. Therefore, all requests should be registered with the context before that time. Note that requests can also be registered using the <a href="/docs/linux/man/3-sasl_auxprop_request/">sasl_auxprop_request</a>(3) &lt;#std-saslman-sasl_auxprop_request-3&gt; function. Most of the functions listed below, however, require a property context which can be obtained by calling <a href="/docs/linux/man/3-sasl_auxprop_getctx/">sasl_auxprop_getctx</a>(3) &lt;#std-saslman-sasl_auxprop_getctx-3&gt;.</p> <h2>API DESCRIPTION</h2> <dl> 
<dt><b>struct propctx *prop_new(unsigned estimate)</b></dt> 
<dd>Create a new property context. Probably unnecessary for application developers to call this at any point.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>estimate</b> – is the estimate of storage needed in total for requests &amp; responses. A value of 0 implies the library default.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a new property context: <b>propctx</b></dd>
</dl>
<dl> 
<dt><b>int prop_dup(struct propctx *src_ctx, struct propctx *dst_ctx)</b></dt> 
<dd>Duplicate a given property context.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>src_ctx</b> (<b>propctx</b>) – Property context to copy.</li> <li><b>dst_ctx</b> (<b>propctx</b>) – Destination context to copy into.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>SASL error code.</dd>
</dl>
<dl> 
<dt><b>int prop_request(struct propctx *ctx, const char **names)</b></dt> 
<dd>Add properties to the request list of a given context.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ctx</b> (<b>propctx</b>) – The property context to add add the request list to.</li> <li><b>names</b> – is the NULL-terminated array of property names, and must persist until the requests are cleared or the context is disposed of with a call to <b>prop_dispose()</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>SASL error code</dd>
</dl>
<dl> 
<dt><b>const struct propval *prop_get(struct propctx *ctx)</b></dt> 
<dd>Fetch out the property values from a context.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>ctx</b> (<b>propctx</b>) – The property context to fetch from.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a NULL-terminated array of property values from the given context.</dd>
</dl>
<dl> 
<dt><b>int prop_getnames(struct propctx *ctx, const char **names, struct propval *vals)</b></dt> 
<dd>Fill in a (provided) array of property values based on a list of property names. This implies that the <b>vals</b> array is at least as long as the <b>names</b> array. The values that are filled in by this call persist until next call to <b>prop_request()</b>, <b>prop_clear()</b>, or <b>prop_dispose()</b> on context. If a name specified here was never requested, then its associated values entry will be set to NULL.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>ctx</b> (<b>propctx</b>) – The property context to fill in.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>number of matching properties that were found, or a SASL error code.</dd>
</dl>
<dl> 
<dt><b>void prop_clear(struct propctx *ctx, int requests)</b></dt> 
<dd>Clear values and (optionally) requests from a property context.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ctx</b> (<b>propctx</b>) – The property context to clear.</li> <li><b>requests</b> – set to 1 if the requests should be cleared, 0 otherwise.</li>
</ul>
<dl> 
<dt><b>void prop_erase(struct propctx *ctx, const char *name)</b></dt> 
<dd>Securely erase the value of a property from a context.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ctx</b> (<b>propctx</b>) – The property context to find the property in.</li> <li><b>name</b> – is the name of the property to erase.</li>
</ul>
<dl> 
<dt><b>void prop_dispose(struct propctx **ctx)</b></dt> 
<dd>Disposes of a property context and NULLifys the pointer.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>ctx</b> (<b>propctx</b>) – The property context to clear.</dd>
</dl>
<dl> 
<dt><b>int prop_format(struct propctx *ctx, const char *sep, int seplen, char *outbuf, unsigned outmax, unsigned *outlen)</b></dt> 
<dd>Format the requested property names into a string. This not intended for use by the application (<i>only</i> <i>by auxprop plugins</i>).</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ctx</b> (<b>propctx</b>) – The property context to extract values from.</li> <li><b>sep</b> – the separator to use for the string</li> <li><b>outbuf</b> – destination string. Caller must allocate the buffer of length <b>outmax</b> (including NUL terminator).</li> <li><b>outlen</b> – if non-NULL, will contain the length of the resulting string (excluding NUL terminator).</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>SASL error code.</dd>
</dl>
<dl> 
<dt><b>int prop_set(struct propctx *ctx, const char *name, const char *value, int vallen)</b></dt> 
<dd>Adds a property value to the context. <i>This is intended for use by auxprop plugins only.</i></dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ctx</b> (<b>propctx</b>) – The property context to add a value to.</li> <li><b>name</b> – the name of the property to receive the new value, or NULL, which implies that the value will be added to the same property as the last call to either <b>prop_set()</b> or <b>prop_setvals()</b>.</li> <li><b>value</b> – the new value (of length <i>vallen</i>)</li> <li><b>vallen</b> – the length of the string <i>value</i>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>SASL error code</dd>
</dl>
<dl> 
<dt><b>int prop_setvals(struct propctx *ctx, const char *name, const char **values)</b></dt> 
<dd>Adds multiple values to a single property. <i>This is intended for use by auxprop plugins only</i>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ctx</b> (<b>propctx</b>) – The property context to add values to.</li> <li><b>name</b> – The name of the property to receive the new value, or NULL, which implies that the values will be added to the same property as the last call to either <b>prop_set()</b> or <b>prop_setvals()</b>.</li> <li><b>values</b> – A NULL-terminated array of values to be added the property.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>SASL error code</dd>
</dl>
<h2>DATA STRUCTURES</h2> <dl> 
<dt><b>type propval</b></dt> 
<dd>A struct holding a name and its property values. A name can have zero or more values.</dd>
</dl> <dl> 
<dt><b>Param name</b></dt> 
<dd><b>const char *</b>. Name of this propval. NULL means end of list.</dd> 
<dt><b>Param values</b></dt> 
<dd><b>const char **</b>. List of string values. If property not found, values == NULL. If property found with no values, then *values == NULL</dd>
</dl>
<dl> 
<dt><b>type propctx</b></dt> 
<dd>A property context.</dd>
</dl> <dl> 
<dt><b>Param values</b></dt> 
<dd>List of property values in this context.</dd> 
<dt><b>Type values</b></dt> 
<dd><b>propval</b> *</dd>
</dl>
<h2>RETURN VALUE</h2>
<p>The property functions that return an int return SASL error codes. See <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;. Those that return pointers will return a valid pointer on success, or NULL on any error.</p> <h2>CONFORMING TO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;, <a href="/docs/linux/man/3-sasl_auxprop_request/">sasl_auxprop_request</a>(3) &lt;#std-saslman-sasl_auxprop_request-3&gt;, <a href="/docs/linux/man/3-sasl_auxprop_getctx/">sasl_auxprop_getctx</a>(3) &lt;#std-saslman-sasl_auxprop_getctx-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>

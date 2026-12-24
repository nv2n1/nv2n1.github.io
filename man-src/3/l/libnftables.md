---

title: "libnftables(3)"
name: "libnftables"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnftables/"
description: "libnftables – nftables frontend library"
---

<p>libnftables – nftables frontend library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nftables/libnftables.h&gt;
struct nft_ctx *nft_ctx_new(uint32_t flags);
void nft_ctx_free(struct nft_ctx *ctx);
bool nft_ctx_get_dry_run(struct nft_ctx *ctx);
void nft_ctx_set_dry_run(struct nft_ctx *ctx, bool dry);
unsigned int nft_ctx_input_get_flags(struct nft_ctx *ctx);
unsigned int nft_ctx_input_set_flags(struct nft_ctx *ctx, unsigned int flags);
unsigned int nft_ctx_output_get_flags(struct nft_ctx *ctx);
void nft_ctx_output_set_flags(struct nft_ctx *ctx, unsigned int flags);
unsigned int nft_ctx_output_get_debug(struct nft_ctx *ctx);
void nft_ctx_output_set_debug(struct nft_ctx *ctx, unsigned int mask);
FILE *nft_ctx_set_output(struct nft_ctx *ctx, FILE *fp);
int nft_ctx_buffer_output(struct nft_ctx *ctx);
int nft_ctx_unbuffer_output(struct nft_ctx *ctx);
const char *nft_ctx_get_output_buffer(struct nft_ctx *ctx);
FILE *nft_ctx_set_error(struct nft_ctx *ctx, FILE *fp);
int nft_ctx_buffer_error(struct nft_ctx *ctx);
int nft_ctx_unbuffer_error(struct nft_ctx *ctx);
const char *nft_ctx_get_error_buffer(struct nft_ctx *ctx);
int nft_ctx_add_include_path(struct nft_ctx *ctx, const char *path);
void nft_ctx_clear_include_paths(struct nft_ctx *ctx);
int nft_ctx_add_var(struct nft_ctx *ctx, const char *var);
void nft_ctx_clear_vars(struct nft_ctx \*ctx);
int nft_run_cmd_from_buffer(struct nft_ctx* *nft, const char *buf);
int nft_run_cmd_from_filename(struct nft_ctx *nft,
                              const char *filename);
Link with -lnftables.</code></pre><h2>DESCRIPTION</h2>
<p>This library was designed with nftables integration into applications in mind. Its API is therefore kept as simple as possible, which somewhat limits its flexibility. Due to support for JSON markup of input and output though, convenience in constructing and parsing of input and output data may be achieved by using a third-party library such as <b>libjansson</b>.</p>
<p>At the very basic level, one has to allocate a new object of type <b>struct nft_ctx</b> using <b>nft_ctx_new</b>() function, then pass commands via <b>nft_run_cmd_from_buffer</b>() or <b>nft_run_cmd_from_filename</b>() functions. By default, any output is written to <b>stdout</b> (or <b>stderr</b> for error messages). These file pointers may be changed using <b>nft_ctx_set_output</b>() and <b>nft_ctx_set_error</b>() functions. On top of that, it is possible to have any output buffered by the library for later retrieval as a static buffer. See <b>nft_ctx_buffer_output</b>() and <b>nft_ctx_buffer_error</b>() functions for details.</p> <h3>nft_ctx_new() and nft_ctx_free()</h3>
<p>These functions aid in nft context management. In order to make use of the library, at least one context object has to be allocated. The context holds temporary data such as caches, library configuration and (if enabled) output and error buffers.</p>
<p>The <b>nft_ctx_new</b>() function allocates and returns a new context object. The parameter <i>flags</i> is unused at this point and should be set to zero. For convenience, the macro <b>NFT_CTX_DEFAULT</b> is defined to that value.</p>
<p>The <b>nft_ctx_free</b>() function frees the context object pointed to by <i>ctx</i>, including any caches or buffers it may hold.</p> <h3>nft_ctx_get_dry_run() and nft_ctx_set_dry_run()</h3>
<p>Dry-run setting controls whether ruleset changes are actually committed on kernel side or not. It allows one to check whether a given operation would succeed without making actual changes to the ruleset. The default setting is <b>false</b>.</p>
<p>The <b>nft_ctx_get_dry_run</b>() function returns the dry-run setting’s value contained in <i>ctx</i>.</p>
<p>The <b>nft_ctx_set_dry_run</b>() function sets the dry-run setting in <i>ctx</i> to the value of <i>dry</i>.</p> <h3>nft_ctx_input_get_flags() and nft_ctx_input_set_flags()</h3>
<p>The flags setting controls the input format.</p>
 <pre>enum {
        NFT_CTX_INPUT_NO_DNS = (1 &lt;&lt; 0),
        NFT_CTX_INPUT_JSON   = (1 &lt;&lt; 1),
};</pre> <p>NFT_CTX_INPUT_NO_DNS</p>
<p>Avoid resolving IP addresses with blocking getaddrinfo(). In that case, only plain IP addresses are accepted.</p>
<p>NFT_CTX_INPUT_JSON: When parsing the input, first try to interpret the input as JSON before falling back to the nftables format. This behavior is implied when setting the NFT_CTX_OUTPUT_JSON flag.</p>
<p>The <b>nft_ctx_input_get_flags</b>() function returns the input flags setting’s value in <i>ctx</i>.</p>
<p>The <b>nft_ctx_input_set_flags</b>() function sets the input flags setting in <i>ctx</i> to the value of <i>val</i> and returns the previous flags.</p> <h3>nft_ctx_output_get_flags() and nft_ctx_output_set_flags()</h3>
<p>The flags setting controls the output format.</p>
 <pre>enum {
        NFT_CTX_OUTPUT_REVERSEDNS     = (1 &lt;&lt; 0),
        NFT_CTX_OUTPUT_SERVICE        = (1 &lt;&lt; 1),
        NFT_CTX_OUTPUT_STATELESS      = (1 &lt;&lt; 2),
        NFT_CTX_OUTPUT_HANDLE         = (1 &lt;&lt; 3),
        NFT_CTX_OUTPUT_JSON           = (1 &lt;&lt; 4),
        NFT_CTX_OUTPUT_ECHO           = (1 &lt;&lt; 5),
        NFT_CTX_OUTPUT_GUID           = (1 &lt;&lt; 6),
        NFT_CTX_OUTPUT_NUMERIC_PROTO  = (1 &lt;&lt; 7),
        NFT_CTX_OUTPUT_NUMERIC_PRIO   = (1 &lt;&lt; 8),
        NFT_CTX_OUTPUT_NUMERIC_SYMBOL = (1 &lt;&lt; 9),
        NFT_CTX_OUTPUT_NUMERIC_TIME   = (1 &lt;&lt; 10),
        NFT_CTX_OUTPUT_NUMERIC_ALL    = (NFT_CTX_OUTPUT_NUMERIC_PROTO |
                                         NFT_CTX_OUTPUT_NUMERIC_PRIO  |
                                         NFT_CTX_OUTPUT_NUMERIC_SYMBOL |
                                         NFT_CTX_OUTPUT_NUMERIC_TIME),
        NFT_CTX_OUTPUT_TERSE          = (1 &lt;&lt; 11),
};</pre> <p>NFT_CTX_OUTPUT_REVERSEDNS</p>
<p>Reverse DNS lookups are performed for IP addresses when printing. Note that this may add significant delay to <b>list</b> commands depending on DNS resolver speed.</p>
<p>NFT_CTX_OUTPUT_SERVICE</p>
<p>Print port numbers as services as described in the /etc/services file.</p>
<p>NFT_CTX_OUTPUT_STATELESS</p>
<p>If stateless output has been requested, then stateful data is not printed. Stateful data refers to those objects that carry run-time data, e.g. the <b>counter</b> statement holds packet and byte counter values, making it stateful.</p>
<p>NFT_CTX_OUTPUT_HANDLE</p>
<p>Upon insertion into the ruleset, some elements are assigned a unique handle for identification purposes. For example, when deleting a table or chain, it may be identified either by name or handle. Rules on the other hand must be deleted by handle, because there is no other way to uniquely identify them. This flag makes ruleset listings include handle values.</p>
<p>NFT_CTX_OUTPUT_JSON</p>
<p>If enabled at compile-time, libnftables accepts input in JSON format and is able to print output in JSON format as well. See <b><a href="/docs/linux/man/5-libnftables-json/">libnftables-json</a></b>(5) for a description of the supported schema. This flag enables JSON output format. If the flag is set, the input will first be tried as JSON format, before falling back to nftables format. This flag implies NFT_CTX_INPUT_JSON.</p>
<p>NFT_CTX_OUTPUT_ECHO</p>
<p>The echo setting makes libnftables print the changes once they are committed to the kernel, just like a running instance of <b>nft monitor</b> would. Amongst other things, this allows one to retrieve an added rule’s handle atomically.</p>
<p>NFT_CTX_OUTPUT_GUID</p>
<p>Display UID and GID as described in the /etc/passwd and /etc/group files.</p>
<p>NFT_CTX_OUTPUT_NUMERIC_PROTO</p>
<p>Display layer 4 protocol numerically.</p>
<p>NFT_CTX_OUTPUT_NUMERIC_PRIO</p>
<p>Display base chain priority numerically.</p>
<p>NFT_CTX_OUTPUT_NUMERIC_SYMBOL</p>
<p>Display expression datatype as numeric value.</p>
<p>NFT_CTX_OUTPUT_NUMERIC_TIME</p>
<p>Display time, day and hour values in numeric format.</p>
<p>NFT_CTX_OUTPUT_NUMERIC_ALL</p>
<p>Display all numerically.</p>
<p>NFT_CTX_OUTPUT_TERSE</p>
<p>If terse output has been requested, then the contents of sets are not printed.</p>
<p>The <b>nft_ctx_output_get_flags</b>() function returns the output flags setting’s value in <i>ctx</i>.</p>
<p>The <b>nft_ctx_output_set_flags</b>() function sets the output flags setting in <i>ctx</i> to the value of <i>val</i>.</p> <h3>nft_ctx_output_get_debug() and nft_ctx_output_set_debug()</h3>
<p>Libnftables supports separate debugging of different parts of its internals. To facilitate this, debugging output is controlled via a bit mask. The bits are defined as such:</p>
 <pre>enum nft_debug_level {
        NFT_DEBUG_SCANNER               = 0x1,
        NFT_DEBUG_PARSER                = 0x2,
        NFT_DEBUG_EVALUATION            = 0x4,
        NFT_DEBUG_NETLINK               = 0x8,
        NFT_DEBUG_MNL                   = 0x10,
        NFT_DEBUG_PROTO_CTX             = 0x20,
        NFT_DEBUG_SEGTREE               = 0x40,
};</pre> <p>NFT_DEBUG_SCANNER</p>
<p>Print LEX debug output.</p>
<p>NFT_DEBUG_PARSER</p>
<p>Print YACC debug output.</p>
<p>NFT_DEBUG_EVALUATION</p>
<p>Print debug information about evaluation phase.</p>
<p>NFT_DEBUG_NETLINK</p>
<p>Print netlink debug output.</p>
<p>NFT_DEBUG_MNL</p>
<p>Print libmnl debug output.</p>
<p>NFT_DEBUG_PROTO_CTX</p>
<p>Print protocol context debug output.</p>
<p>NFT_DEBUG_SEGTREE</p>
<p>Print segtree (i.e. interval sets) debug output.</p>
<p>The <b>nft_ctx_output_get_debug</b>() function returns the debug output setting’s value in <i>ctx</i>.</p>
<p>The <b>nft_ctx_output_set_debug</b>() function sets the debug output setting in <i>ctx</i> to the value of <i>mask</i>.</p> <h3>Controlling library standard and error output</h3>
<p>By default, any output from the library (e.g., after a <b>list</b> command) is written to <i>stdout</i> and any error messages are written to <i>stderr</i>. To give applications control over them, there are functions to assign custom file pointers as well as having the library buffer what would be written for later retrieval in a static buffer. This buffer is guaranteed to be null-terminated and must not be freed. Note that the retrieval functions rewind the buffer position indicator. Further library output will probably overwrite the buffer content and potentially render it invalid (due to reallocation).</p>
<p>The <b>nft_ctx_set_output</b>() and <b>nft_ctx_set_error</b>() functions set the output or error file pointer in <i>ctx</i> to the value of <i>fp</i>. They return the previous value to aid in temporary file pointer overrides. On error, these functions return NULL. This happens only if <i>fp</i> is NULL or invalid (tested using <b>ferror</b>() function).</p>
<p>The <b>nft_ctx_buffer_output</b>() and <b>nft_ctx_buffer_error</b>() functions enable library standard or error output buffering. The functions return zero on success, non-zero otherwise. This may happen if the internal call to <b>fopencookie</b>() failed.</p>
<p>The <b>nft_ctx_unbuffer_output</b>() and <b>nft_ctx_unbuffer_error</b>() functions disable library standard or error output buffering. On failure, the functions return non-zero which may only happen if buffering was not enabled at the time the function was called.</p>
<p>The <b>nft_ctx_get_output_buffer</b>() and <b>nft_ctx_get_error_buffer</b>() functions return a pointer to the buffered output (which may be empty).</p> <h3>nft_ctx_add_include_path() and nft_ctx_clear_include_path()</h3>
<p>The <b>include</b> command in nftables rulesets allows one to outsource parts of the ruleset into a different file. The include path defines where these files are searched for. Libnftables allows one to have a list of those paths which are searched in order. The default include path list contains a single compile-time defined entry (typically <i>/etc/</i>).</p>
<p>The <b>nft_ctx_add_include_path</b>() function extends the list of include paths in <i>ctx</i> by the one given in <i>path</i>. The function returns zero on success or non-zero if memory allocation failed.</p>
<p>The <b>nft_ctx_clear_include_paths</b>() function removes all include paths, even the built-in default one.</p> <h3>nft_ctx_add_var() and nft_ctx_clear_vars()</h3>
<p>The <b>define</b> command in nftables ruleset allows one to define variables.</p>
<p>The <b>nft_ctx_add_var</b>() function extends the list of variables in <i>ctx</i>. The variable must be given in the format <i>key=value</i>. The function returns zero on success or non-zero if the variable is malformed.</p>
<p>The <b>nft_ctx_clear_vars</b>() function removes all variables.</p> <h3>nft_run_cmd_from_buffer() and nft_run_cmd_from_filename()</h3>
<p>These functions perform the actual work of parsing user input into nftables commands and executing them.</p>
<p>The <b>nft_run_cmd_from_buffer</b>() function passes the command(s) contained in <i>buf</i> (which must be null-terminated) to the library, respecting settings and state in <i>nft</i>.</p>
<p>The <b>nft_run_cmd_from_filename</b>() function passes the content of <i>filename</i> to the library, respecting settings and state in <i>nft</i>.</p>
<p>Both functions return zero on success. A non-zero return code indicates an error while parsing or executing the command. This event should be accompanied by an error message written to library error output.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
#include &lt;nftables/libnftables.h&gt;
int main(void)
{
        char *list_cmd = &quot;list ruleset&quot;;
        struct nft_ctx *nft;
        const char *output, *p;
        char buf[256];
        int rc = 0;
        nft = nft_ctx_new(NFT_CTX_DEFAULT);
        if (!nft)
                return 1;
        while (1) {
                if (nft_ctx_buffer_output(nft) ||
                    nft_run_cmd_from_buffer(nft, list_cmd)) {
                        rc = 1;
                        break;
                }
                output = nft_ctx_get_output_buffer(nft);
                if (strlen(output)) {
                        printf(&quot;\nThis is the current ruleset:\n| &quot;);
                        for (p = output; *(p + 1); p++) {
                                if (*p == '\n')
                                        printf(&quot;\n| &quot;);
                                else
                                        putchar(*p);
                        }
                        putchar('\n');
                } else {
                        printf(&quot;\nCurrent ruleset is empty.\n&quot;);
                }
                nft_ctx_unbuffer_output(nft);
                printf(&quot;\nEnter command ('q' to quit): &quot;);
                fflush(stdout);
                fgets(buf, 256, stdin);
                if (strlen(buf))
                        buf[strlen(buf) - 1] = '\0';
                if (buf[0] == 'q' &amp;&amp; buf[1] == '\0')
                        break;
                if (nft_run_cmd_from_buffer(nft, buf)) {
                        rc = 1;
                        break;
                }
        }
        nft_ctx_free(nft);
        return rc;
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-libnftables-json/">libnftables-json</a></b>(5), <b><a href="/docs/linux/man/8-nft/">nft</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>Phil Sutter</b> &lt;phil@nwl.cc&gt;</p>
<p>Author.</p>

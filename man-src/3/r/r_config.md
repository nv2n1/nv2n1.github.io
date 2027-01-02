---
title: "r_config(3)"
name: "r_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_config/"
description: "r_config – Configuration management library for radare2"
---

<p><code>r_config</code> – Configuration management library for radare2</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_config.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_config</code> API implements the configuration registry used by radare2 and its subcommands. It stores named configuration keys (strings, integers and booleans), metadata (description, options and read-only flags), and supports setters/getters so components can react to configuration changes. Common uses include global defaults (architecture, bits), binding config keys to internal variables, temporary overrides for an operation and serializing configuration into project files.</p>
<p>The primary container is <var>struct r_config_t</var>, which keeps a list and hash table of <var>struct r_config_node_t</var>, each node holding the key name, value, type flags, optional callbacks and a human-readable description.</p> <h2>INITIALIZATION</h2>
<p>Create and destroy configuration objects. An `RConfig` is typically attached to a higher-level context (for example a `RCore` instance keeps one `RConfig`). Cloning produces a shallow copy of nodes suitable for temporary manipulation.</p> <pre>/* prototypes */
RConfig *r_config_new(void *user);
RConfig *r_config_clone(RConfig *cfg);
void r_config_free(RConfig *cfg);</pre> <pre>RConfig *cfg = r_config_new (core);
/* ... use cfg ... */
r_config_free (cfg);</pre> <h2>SETTING VALUES</h2>
<p>Setters update or create nodes and may call a node setter callback. Use the `_cb` variants or `r_config_set_setter*` helpers to bind a setter to propagate the change to internal state (see `libr/config/callback.c`).</p> <pre>/* prototypes */
RConfigNode *r_config_set(RConfig *cfg, const char *name, const char *value);
RConfigNode *r_config_set_i(RConfig *cfg, const char *name, const ut64 i);
RConfigNode *r_config_set_b(RConfig *cfg, const char *name, bool b);
RConfigNode *r_config_set_cb(RConfig *cfg, const char *name, const char *value, RConfigCallback cb);
RConfigNode *r_config_set_i_cb(RConfig *cfg, const char *name, int ivalue, RConfigCallback cb);
RConfigNode *r_config_set_b_cb(RConfig *cfg, const char *name, bool bvalue, RConfigCallback cb);
bool r_config_set_setter(RConfig *cfg, const char *key, RConfigCallback cb);</pre> <p>Notes: - When a node has a setter, it is invoked after the new value is parsed. <br/> If the setter returns false the previous value is restored. - The `r_config_set*` helpers create nodes if they do not exist; use <br/> `r_config_node_new` for manual node construction when you need to <br/> populate options or a long description first.</p> <pre>/* example: CLI-style configuration used in many binaries */
r_config_set (cfg, &quot;asm.arch&quot;, &quot;x86&quot;);
r_config_set_i (cfg, &quot;asm.bits&quot;, 64);
r_config_set_b (cfg, &quot;scr.interactive&quot;, false);</pre> <h2>GETTING VALUES</h2>
<p>Accessors return the current effective value for a key. If a node has an attached getter callback it may compute values on demand.</p> <pre>/* prototypes */
const char *r_config_get(RConfig *cfg, const char *name);
ut64 r_config_get_i(RConfig *cfg, const char *name);
bool r_config_get_b(RConfig *cfg, const char *name);
bool r_config_toggle(RConfig *cfg, const char *name);
bool r_config_rm(RConfig *cfg, const char *name);</pre> <pre>const char *arch = r_config_get (cfg, &quot;asm.arch&quot;);
ut64 bits = r_config_get_i (cfg, &quot;asm.bits&quot;);
bool pseudo = r_config_get_b (cfg, &quot;asm.pseudo&quot;);
r_config_toggle (cfg, &quot;asm.pseudo&quot;);</pre> <h2>ADVANCED FEATURES</h2>
<p>This section covers higher-level utilities used in real radare2 code: locks, short expression evaluation (used by CLI option parsers), bulk listing and the hold/restore pattern which captures values to restore them later.</p> <pre>/* prototypes */
void r_config_lock(RConfig *cfg, bool lock);
char *r_config_eval(RConfig *cfg, const char *str, bool many, bool *error);
RConfigHold *r_config_hold_new(RConfig *cfg);
bool r_config_hold(RConfigHold *h, ...);
void r_config_hold_restore(RConfigHold *h);
void r_config_hold_free(RConfigHold *h);
void r_config_bump(RConfig *cfg, const char *key);
char *r_config_list(RConfig *cfg, const char *str, int rad);</pre> <p>Behavior and tips: - `r_config_lock` sorts nodes and flips a lock flag (useful before <br/> serializing a stable snapshot). - `r_config_eval` understands `key=value` to set keys, `key.` to list <br/> matching keys, and colon-separated lists when `many` is true; this <br/> mirrors how CLI handlers parse compact config expressions. - `r_config_hold_new` + `r_config_hold` capture current values for a list <br/> of keys; `r_config_hold_restore` restores them. This mirrors patterns <br/> used when temporarily switching architectures or analysis depth.</p> <pre>/* hold/restore example (used in several core components) */
RConfigHold *hold = r_config_hold_new (cfg);
r_config_hold (hold, &quot;asm.arch&quot;, &quot;asm.bits&quot;, NULL);
/* temporarily override */
r_config_set (cfg, &quot;asm.arch&quot;, &quot;arm&quot;);
r_config_set_i (cfg, &quot;asm.bits&quot;, 32);
/* restore original */
r_config_hold_restore (hold);
r_config_hold_free (hold);</pre> <h2>NODE MANAGEMENT</h2>
<p>Direct node manipulation is useful when registering a config key with a long description, a collection of valid options or custom setter/getter callbacks. Most callers use the `r_config_set*` helpers which create nodes implicitly; use the node API for more control.</p> <pre>/* prototypes */
RConfigNode *r_config_node_new(const char *name, const char *value);
RConfigNode *r_config_node_get(RConfig *cfg, const char *name);
RConfigNode *r_config_node_desc(RConfigNode *node, const char *desc);
void r_config_node_add_option(RConfigNode *node, const char *option);
void r_config_node_purge_options(RConfigNode *node);
char *r_config_node_tostring(RConfigNode *node);
void r_config_node_free(void *n);</pre> <pre>/* create a node with options and description */
RConfigNode *node = r_config_node_new (&quot;custom.var&quot;, &quot;default&quot;);
r_config_node_desc (node, &quot;Description for UI and help output&quot;);
r_config_node_add_option (node, &quot;opt1&quot;);
r_config_node_add_option (node, &quot;opt2&quot;);
/* attach node into cfg (internal helpers in libr/config do this) */
r_config_node_free (node);</pre> <h2>SERIALIZATION</h2>
<p>Serialize and unserialize configuration into an `Sdb` database. These routines are used when saving/loading projects so configuration survives between sessions.</p> <pre>/* prototypes */
void r_config_serialize(RConfig * R_NONNULL config, Sdb * R_NONNULL db);
bool r_config_unserialize(RConfig * R_NONNULL config, Sdb * R_NONNULL db, char ** R_NULLABLE err);</pre> <pre>Sdb *db = sdb_new0 ();
r_config_serialize (cfg, db);
/* write sdb to disk via sdb API */
sdb_free (db);</pre> <h2>EXAMPLES</h2>
<p>Examples below demonstrate patterns taken from real radare2 code: binding config keys to variables, temporary overrides, and evaluating compact config expressions.</p> <pre>#include &lt;r_config.h&gt;

int main(void) {
    RConfig *cfg = r_config_new (NULL);

    /* common set/get pattern used in many binaries */
    r_config_set (cfg, &quot;asm.arch&quot;, &quot;x86&quot;);
    r_config_set_i (cfg, &quot;asm.bits&quot;, 64);
    printf (&quot;Arch: %s0, r_config_get (cfg, &quot;asm.arch&quot;));

    /* bind a config key to a C variable using setter helpers (see
     * libr/config/callback.c for the implementation used in the tree): */
    int term_color = 0;
    r_config_set_setter_i (cfg, &quot;scr.color&quot;, &amp;term_color);
    r_config_set_i (cfg, &quot;scr.color&quot;, 2); /* updates term_color */

    /* temporarily override and restore: */
    RConfigHold *hold = r_config_hold_new (cfg);
    r_config_hold (hold, &quot;asm.arch&quot;, &quot;asm.bits&quot;, NULL);
    r_config_set (cfg, &quot;asm.arch&quot;, &quot;arm&quot;);
    r_config_set_i (cfg, &quot;asm.bits&quot;, 32);
    r_config_hold_restore (hold);
    r_config_hold_free (hold);

    /* evaluate a compact CLI expression (used in CLI parsing code): */
    char *res = r_config_eval (cfg, &quot;asm.arch=arm:asm.bits=32&quot;, true, NULL);
    free (res);

    r_config_free (cfg);
    return 0;
}</pre> <h2>SEE ALSO</h2>
<p>r_core(3), r_util(3)</p>

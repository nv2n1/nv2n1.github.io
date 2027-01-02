---
title: "r_search(3)"
name: "r_search"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_search/"
description: "r_search – radare2 search library"
---

<p><code>r_search</code> – radare2 search library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_search.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_search</code> library provides comprehensive search capabilities for radare2, supporting various search modes including keyword search, regular expressions, cryptographic patterns, strings, and more. It allows for efficient searching through binary data with customizable callbacks and hit management.</p>
<p>The core structure is <var>RSearch</var>, which manages search keywords, modes, callbacks, and search results.</p> <h2>INITIALIZATION</h2>
<p>Initialization covers creating and freeing a search context. Use these routines to allocate a fresh RSearch object configured for a search mode before adding keywords or running updates; free it when you no longer need the search context to avoid memory leaks.</p>
<p><var>RSearch *</var> <code>r_search_new</code>(<var>int mode</var>)</p>
<p>Allocates and returns a new search context initialized for the given `mode` (for example `R_SEARCH_KEYWORD` or `R_SEARCH_STRING`). The returned object owns internal lists and state used by subsequent API calls.</p>
<p><var>void</var> <code>r_search_free</code>(<var>RSearch *s</var>)</p>
<p>Releases all resources held by the search context, including keyword and hit lists. Do not call any other `r_search_*` functions with `s` after freeing it.</p> <h2>KEYWORD MANAGEMENT</h2>
<p>Keywords describe the byte sequences, strings or patterns you want to find. Create keywords with the `r_search_keyword_new*` helpers and add them to the `RSearch` context. In practice keywords are used to implement literal byte searches (hex or binary), case-sensitive or -insensitive string searches, and regular expression matching. For example, `r_anal_preludes` uses `r_search_keyword_new_hexstr` to build prelude patterns for function detection.</p>
<p><var>RSearchKeyword *</var> <code>r_search_keyword_new</code>(<var>const ut8 *kw</var>, <var>int kwlen</var>, <var>const ut8 *bm</var>, <var>int bmlen</var>, <var>const char *data</var>)</p>
<p>Creates a binary keyword with optional binary mask. `kw`/`kwlen` specify the pattern bytes; `bm` is an optional mask applied per-byte.</p>
<p><var>RSearchKeyword *</var> <code>r_search_keyword_new_str</code>(<var>const char *kw</var>, <var>const char *bm</var>, <var>const char *data</var>, <var>bool icase</var>)</p>
<p>Creates a keyword from a C string; `icase` controls case sensitivity. Use this for human-readable searches (e.g. symbol names embedded in the binary).</p>
<p><var>RSearchKeyword *</var> <code>r_search_keyword_new_hexstr</code>(<var>const char *xs</var>, <var>const char *data</var>)</p>
<p>Parses a hex string (like &quot;9090cc&quot;) to create a binary keyword. Useful when the search pattern is expressed as hexpairs (the core search command constructs keywords this way).</p>
<p><var>RSearchKeyword *</var> <code>r_search_keyword_new_regexp</code>(<var>const char *str</var>, <var>const char *data</var>)</p>
<p>Compiles a regular expression into a keyword for `R_SEARCH_REGEXP` mode.</p>
<p><var>bool</var> <code>r_search_kw_add</code>(<var>RSearch *s</var>, <var>RSearchKeyword *kw</var>)</p>
<p>Appends the keyword `kw` to the search context `s`. The search context keeps ownership of added keywords and will free them when `r_search_free` or `r_search_kw_reset` is called.</p> <h2>SEARCHING</h2>
<p>Searching covers feeding data to the search engine and retrieving hits. You can push raw buffers directly with `r_search_update`, read ranges from an `RIO` implementation using `r_search_update_read`, or search a complete buffer and obtain a ready-made list of hits using `r_search_find`. For large inputs distributed across mapped regions use `r_search_maps` to iterate over the IO maps and call `r_search_update_read` for each map — the core `search` command does this to scan an entire binary efficiently.</p>
<p><var>int</var> <code>r_search_update</code>(<var>RSearch *s</var>, <var>ut64 from</var>, <var>const ut8 *buf</var>, <var>long len</var>)</p>
<p>Process `len` bytes from `buf` starting at virtual address `from`. The active `s-&gt;update` handler is invoked depending on the search mode set by `r_search_set_mode`.</p>
<p><var>int</var> <code>r_search_update_read</code>(<var>RSearch *s</var>, <var>ut64 from</var>, <var>ut64 to</var>)</p>
<p>Read data from the configured I/O callbacks (or `s-&gt;consb`) in the address range [`from`, `to`) and run the search over that data. This is convenient to scan memory or file-backed regions without allocating a single large buffer.</p>
<p><var>RList *</var> <code>r_search_find</code>(<var>RSearch *s</var>, <var>ut64 addr</var>, <var>const ut8 *buf</var>, <var>int len</var>)</p>
<p>Convenience wrapper that sets an internal callback which collects hits into a `RList` and calls `r_search_update`. Use it when you already have the buffer to search and need a quick list of hits.</p> <h2>SEARCH MODES</h2>
<p>Different search engines are implemented behind `RSearch` (keyword, regexp, strings, crypto heuristics). Choose the right mode with `r_search_set_mode` before adding keywords or invoking updates; some modes (like `R_SEARCH_RABIN_KARP`) expect a different workflow and do not use `r_search_update` directly.</p>
<p><var>int</var> <code>r_search_set_mode</code>(<var>RSearch *s</var>, <var>int mode</var>)</p>
<p>Selects the active search algorithm for the context `s` (for example `R_SEARCH_KEYWORD`, `R_SEARCH_REGEXP`, `R_SEARCH_STRING`, `R_SEARCH_AES`, etc.). The function sets internal handlers used by `r_search_update`.</p> <h2>STRINGS</h2>
<p>String search mode detects sequences of printable characters (C-strings, UTF-16 wide strings, etc.). Use `r_search_strings` to run the string extraction and `r_search_set_string_limits` to tune what counts as a string (minimum and maximum length). This is helpful for harvesting embedded identifiers, paths or textual data from a binary before running more targeted keyword searches.</p>
<p><var>int</var> <code>r_search_strings</code>(<var>RSearch *s</var>, <var>ut32 min</var>, <var>ut32 max</var>)</p>
<p>Scans for printable strings with length between `min` and `max` and records them as hits.</p>
<p><var>bool</var> <code>r_search_set_string_limits</code>(<var>RSearch *s</var>, <var>ut32 min</var>, <var>ut32 max</var>)</p>
<p>Configure the minimum (`min`) and maximum (`max`) string lengths considered when scanning in string mode. The function returns `false` if `max` is non-zero and smaller than `min`.</p> <h2>RANGES</h2>
<p>Ranges control which address intervals are scanned when the search engine reads from I/O. Adding ranges is useful when you want to restrict the search to sections, mapped regions, or other subsets of the address space and skip unmapped or irrelevant areas.</p>
<p><var>int</var> <code>r_search_range_add</code>(<var>RSearch *s</var>, <var>ut64 from</var>, <var>ut64 to</var>)</p>
<p>Include the half-open interval [`from`, `to`) in the set of ranges that `r_search_update_read` may iterate over.</p>
<p><var>int</var> <code>r_search_range_reset</code>(<var>RSearch *s</var>)</p>
<p>Remove all previously added ranges.</p> <h2>CALLBACKS</h2>
<p>Callbacks let you stream matches as they are found, or customize how data is read for `r_search`. The typical pattern used in core is to set a callback that appends `RSearchHit` objects into a list or emits JSON output. Callbacks are also used to interrupt searches early (for example when a maximum number of hits was reached).</p>
<p><var>void</var> <code>r_search_set_callback</code>(<var>RSearch *s</var>, <var>RSearchCallback callback</var>, <var>void *user</var>)</p>
<p>Register a hit callback. The callback receives the matching `RSearchKeyword`, the `user` pointer and the `addr` of the hit. Return values from the callback can control search continuation.</p>
<p><var>void</var> <code>r_search_set_read_cb</code>(<var>RSearch *s</var>, <var>RSearchRCb cb</var>, <var>void *user</var>)</p>
<p>Provide a custom read callback used by `r_search_update_read` to access the backing I/O. Core uses the default I/O when this is not set.</p> <h2>HITS</h2>
<p>A hit represents a successful match of a keyword at a given virtual address. Hits can be created internally by the engine or explicitly via `r_search_hit_new`. When no callback is set hits are stored in `s-&gt;hits` and can be consumed after the search finishes.</p>
<p><var>int</var> <code>r_search_hit_new</code>(<var>RSearch *s</var>, <var>RSearchKeyword *kw</var>, <var>ut64 addr</var>)</p>
<p>Append a hit for `kw` found at `addr` into the internal hits list. The function enforces alignment and overlap rules configured on the search context and returns status codes used by `r_search_update`.</p> <h2>RESET</h2>
<p>Reset routines reinitialize search state between runs and allow switching modes without leaking state. Use `r_search_begin` before starting a new search pass if you want to preserve keywords but clear per-search counters; use `r_search_kw_reset` to remove all keywords.</p>
<p><var>void</var> <code>r_search_reset</code>(<var>RSearch *s</var>, <var>int mode</var>)</p>
<p>Reset the context and set a new `mode`. This clears hit counters and reconfigures internal handlers.</p>
<p><var>void</var> <code>r_search_kw_reset</code>(<var>RSearch *s</var>)</p>
<p>Remove all keywords and clear any stored leftover buffers used by some search algorithms.</p> <h2>PATTERNS</h2>
<p>Pattern settings control heuristics such as pattern size used for block-similarity searches and delta/differential searches. Adjust these when searching for repetitive or structured data blocks.</p>
<p><var>void</var> <code>r_search_pattern_size</code>(<var>RSearch *s</var>, <var>int size</var>)</p>
<p>Set the pattern size used by pattern-based search algorithms.</p> <h2>EXAMPLES</h2>
<p>The examples below illustrate realistic usage patterns found in core code: creating keywords from prelude hex strings, searching entire mapped regions and collecting hits via a callback.</p>
<p>1) Simple keyword search returning a list</p> <pre>RSearch *s = r_search_new (R_SEARCH_KEYWORD);
RSearchKeyword *kw = r_search_keyword_new_str (&quot;password&quot;, NULL, NULL, false);
if (!r_search_kw_add (s, kw)) { /* handle error */ }
// Convenience: r_search_find collects hits into a new RList using an internal callback
RList *hits = r_search_find (s, 0x1000, buffer, 1024);
// iterate `hits` and free it when done</pre> <p>2) Using a callback to stream hits (pattern from core: `listcb`)</p> <pre>static int listcb(RSearchKeyword *k, void *user, ut64 addr) {
    RSearchHit *hit = R_NEW0 (RSearchHit);
    if (!hit) { return 0; }
    hit-&gt;kw = k; hit-&gt;addr = addr; r_list_append (user, hit);
    return 1;
}

RSearch *s = r_search_new (R_SEARCH_KEYWORD);
// add keywords...
r_search_set_callback (s, listcb, my_hits_list);
r_search_update_read (s, map_from, map_to);</pre> <p>3) Searching entire IO maps (as `r_search_maps` does in the interactive command)</p> <pre>// prepare search context and keywords
int rc = r_search_maps (s, core-&gt;io-&gt;maps);
// `r_search_maps` calls `r_search_update_read` for each mapped region</pre> <p>4) Building preludes from architecture session data (used by `r_anal_preludes`)</p> <pre>// r_anal_preludes builds a RList of RSearchKeyword* with `r_search_keyword_new_hexstr`:
RList *preludes = r_anal_preludes (anal);
// then keywords are appended to a search context to match known function entry patterns</pre> <p>5) String extraction and limits</p> <pre>r_search_set_mode (s, R_SEARCH_STRING);
r_search_set_string_limits (s, 4, 256);
r_search_update_read (s, base, base + size);</pre> <h2>SEE ALSO</h2>
<p>r_io(3), r_core(3)</p>

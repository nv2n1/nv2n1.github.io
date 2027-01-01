---
title: "libinn_tst(3)"
name: "libinn_tst"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libinn_tst/"
description: "tst – Ternary search trie functions"
---

<p>tst – Ternary search trie functions</p> <h2>SYNOPSIS</h2>
<pre><code>    #include &lt;inn/tst.h&gt;
    enum tst_constants {
        TST_OK,
        TST_NULL_KEY,
        TST_NULL_DATA,
        TST_DUPLICATE_KEY,
        TST_REPLACE
    };
    struct tst;
    struct tst *tst_init(int node_line_width);
    void tst_cleanup(struct tst *tst);
    int tst_insert(struct tst *tst, const unsigned char *key,
                   void *data, int option, void **exist_ptr);
    void *tst_search(struct tst *tst, const unsigned char *key);
    void *tst_delete(struct tst *tst, const unsigned char *key);</code></pre><h2>DESCRIPTION</h2>
<p><b>tst_init</b> allocates memory for members of <i>struct tst</i>, and allocates the first <i>node_line_width</i> nodes. A NULL pointer is returned by <b>tst_init</b> if any part of the memory allocation fails. On success, a pointer to a <i>struct tst</i> is returned.</p>
<p>The value for <i>node_line_width</i> must be chosen very carefully. One node is required for every character in the tree. If you choose a value that is too small, your application will spend too much time calling <a href="/docs/linux/man/3-malloc/">malloc</a>(3) and your node space will be too spread out. Too large a value is just a waste of space.</p>
<p><b>tst_cleanup</b> frees all memory allocated to nodes, internal structures, as well as <i>tst</i> itself.</p>
<p><b>tst_insert</b> inserts the string <i>key</i> into the tree. Behavior when a duplicate key is inserted is controlled by <i>option</i>. If <i>key</i> is already in the tree, then &quot;TST_DUPLICATE_KEY&quot; is returned, and the data pointer for the existing key is placed in <i>exist_ptr</i>. If <i>option</i> is set to &quot;TST_REPLACE&quot;, then the existing data pointer for the existing key is replaced by <i>data</i>. Note that the old data pointer will still be placed in <i>exist_ptr</i>.</p>
<p>If a duplicate key is encountered and <i>option</i> is not set to &quot;TST_REPLACE&quot;, then &quot;TST_DUPLICATE_KEY&quot; is returned. If <i>key</i> is zero length, then &quot;TST_NULL_KEY&quot; is returned. A successful insert or replace returns &quot;TST_OK&quot;. A return value of &quot;TST_ERROR&quot; indicates that a memory allocation error occurred while trying to grow the node free.</p>
<p>Note that the <i>data</i> argument must never be &quot;NULL&quot;. If it is, then calls to <b>tst_search</b> will fail for a key that exists because the data value was set to &quot;NULL&quot;, which is what <b>tst_search</b> returns. If you just want a simple existence tree, use the <b>tst</b> pointer as the data pointer.</p>
<p><b>tst_search</b> finds the string <i>key</i> in the tree if it exists and returns the data pointer associated with that key.</p>
<p>If <i>key</i> is not found then &quot;NULL&quot; is returned, otherwise the data pointer associated with <i>key</i> is returned.</p>
<p><b>tst_delete</b> deletes the string <i>key</i> from the tree if it exists and returns the data pointer associated with that key.</p>
<p>If <i>key</i> is not found, then &quot;NULL&quot; is returned, otherwise the data pointer associated with <i>key</i> is returned.</p> <h2>HISTORY</h2>
<p>Converted to POD from Peter A. Friend's ternary search trie documentation by Alex Kiernan &lt;alex.kiernan@thus.net&gt; for InterNetNews 2.4.0.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libinn/">libinn</a>(3).</p>

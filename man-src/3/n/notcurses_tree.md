---
title: "notcurses_tree(3)"
name: "notcurses_tree"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_tree/"
description: "notcurses_tree – high-level hierarchical line-based data"
---

<p>notcurses_tree – high-level hierarchical line-based data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>struct nctree;
struct ncplane;
typedef struct nctree_item {
  void* curry;
  struct nctree_item* subs;
  unsigned subcount;
} nctree_item;
typedef struct nctree_options {
  const nctree_item* items; // top-level nctree_item array
  unsigned count;           // size of |items|
  int (*nctreecb)(struct ncplane*, void*, int); // item callback
  int indentcols;           // columns to indent per hierarchy
  uint64_t flags;           // bitfield of NCTREE_OPTION_*
} nctree_options;
    </pre> </dd>
</dl><pre><code>struct nctree* nctree_create(struct ncplane* n, const nctree_options* opts);
struct ncplane* nctree_plane(struct nctree* n);
int nctree_redraw(struct nctree* n);
bool nctree_offer_input(struct nctree* n, const ncinput* ni);
void* nctree_focused(struct nctree* n);
void* nctree_next(struct nctree* n);
void* nctree_prev(struct nctree* n);
void* nctree_goto(struct nctree* n, const int* path, int* failpath);
int nctree_add(struct nctree* n, const unsigned* path, const nctree_item* add);
int nctree_del(struct nctree* n, const unsigned* path);
void nctree_destroy(struct nctree* n);</code></pre><h2>DESCRIPTION</h2>
<p><b>nctree</b>s organize hierarchical items, and allow them to be browsed. Each item can have arbitrary subitems. Items can be collapsed and expanded. The display supports scrolling and searching.</p>
<p>An <b>nctree</b> cannot be empty. <b>count</b> must be non-zero, and <b>items</b> must not be <b>NULL</b>. The callback function <b>nctreecb</b> must also be non-<b>NULL</b>.</p>
<p>The callback function <b>nctreecb</b> is called on tree items when the tree is redrawn. It will be called on each visible item, and any item which has become hidden. If the item is newly hidden, the <b>ncplane</b> argument will be <b>NULL</b>. If the item is newly visible, the <b>ncplane</b> argument will be an empty plane. If the item was already visible, the <b>ncplane</b> argument will be the same plane passed before. If the item has not changed since the last time the callback was invoked, there is no need to change the plane, and the callback can return immediately. Otherwise, the plane ought be drawn by the callback. Any unused rows ought be trimmed away using <b>ncplane_resize</b>. If the plane is expanded in the callback, it will be shrunk back down by the widget. The <b>int</b> parameter indicates distance from the focused item. If the parameter is negative, the item is before the focused item; a positive parameter implies that the item follows the focused item; the focused item itself is passed zero.</p>
<p><b>nctree_goto</b>, <b>nctree_add</b>, and <b>nctree_del</b> all use the concept of a <b></b><b><i>path</i></b><b></b>. A path is an array of <b>unsigned</b> values, terminated by <b>UINT_MAX</b>, with each successive value indexing into the hierarchy thus far. The root node of the <b>nctree</b> thus always has a 2-element path of [0, <b>UINT_MAX</b>].</p> <h2>RETURN VALUES</h2>
<p><b>nctree_create</b> returns <b>NULL</b> for invalid options. This includes a <b>NULL</b> <b>items</b> or <b>nctreecb</b> field, or a zero <b>count</b> field.</p>
<p><b>nctree_next</b> and <b>nctree_prev</b> both return the <b>curry</b> pointer from the newly-focused item. <b>nctree_focused</b> returns the <b>curry</b> pointer from the already-focused item.</p>
<p><b>nctree_goto</b> returns the <b>curry</b> pointer from the newly-focused item. If <b></b><b><i>path</i></b><b></b> is invalid, the first invalid hierarchy level is written to <b></b><b><i>failpath</i></b><b></b>, and <b>NULL</b> is returned. If <b></b><b><i>path</i></b><b></b> is valid, the value -1 is written to <b></b><b><i>failpath</i></b><b></b>. Since it is possible for a <b></b><b><i>curry</i></b><b></b> pointer to be <b>NULL</b>, one should check <b></b><b><i>failpath</i></b><b></b> before assuming the operation failed.</p>
<p><b>nctree_add</b> and <b>nctree_del</b> both return -1 for an invalid <b></b><b><i>path</i></b><b></b>, and 0 otherwise.</p> <h2>NOTES</h2>
<p><b>nctree</b> shares many properties with <b>notcurses_reel</b>. Unlike the latter, <b>nctree</b>s support arbitrary hierarchical levels.</p>
<p><b>nctree</b> used to only handle static data, but <b>nctree_add</b> and <b>nctree_del</b> were added in Notcurses 3.0.1.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_input(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_reel(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>

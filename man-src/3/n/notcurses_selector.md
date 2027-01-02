---
title: "notcurses_selector(3)"
name: "notcurses_selector"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_selector/"
description: "notcurses_selector – high level widget for selecting from a set"
---

<p>notcurses_selector – high level widget for selecting from a set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>struct ncplane;
struct notcurses;
struct ncselector;
struct ncselector_item {
  const char* option;
  const char* desc;
};
typedef struct ncselector_options {
  const char* title; // title may be NULL, inhibiting riser
  const char* secondary; // secondary may be NULL
  const char* footer; // footer may be NULL
  struct ncselector_item* items; // initial items and descriptions
  // default item (selected at start)
  unsigned defidx;
  // maximum number of options to display at once
  unsigned maxdisplay;
  // exhaustive styling options
  uint64_t opchannels;   // option channels
  uint64_t descchannels; // description channels
  uint64_t titlechannels;// title channels
  uint64_t footchannels; // secondary and footer channels
  uint64_t boxchannels;  // border channels
  uint64_t flags;        // bitfield over NCSELECTOR_OPTION_*
} ncselector_options;
    </pre> </dd>
</dl><pre><code>struct ncselector* ncselector_create(struct ncplane* n, const ncselector_options* opts);
int ncselector_additem(struct ncselector* n, const struct ncselector_item* item);
int ncselector_delitem(struct ncselector* n, const char* item);
const char* ncselector_selected(const struct ncselector* n);
struct ncplane* ncselector_plane(struct ncselector* n);
const char* ncselector_previtem(struct ncselector* n);
const char* ncselector_nextitem(struct ncselector* n);
bool ncselector_offer_input(struct ncselector* n, const ncinput* nc);</code></pre><p>void ncselector_destroy(struct ncselector* n, char item);**</p><h2>DESCRIPTION</h2>
<p>A selector widget presents a list of items (possibly more than can be displayed at once). It facilitates a choice of zero or one item from the list.</p> <h2>NOTES</h2>
<p>The <b>ncplane</b> <b>n</b> provided to <b>ncselector_create</b> must not be <b>NULL</b>. It will be freely resized by the new <b>ncselector</b>, and thus cannot be the standard plane. <b>ncselector_selected</b> returns the currently-selected option. <b>ncselector_additem</b> and <b>ncselector_delitem</b> allow items to be added and deleted on the fly (a static set of items can all be provided in the <b>ncselector_create</b> call). The backing plane will be resized as necessary for item changes.</p>
<p><b>ncselector_nextitem</b> and <b>ncselector_previtem</b> select the next (down) or previous (up) option, scrolling if necessary. It is safe to call these functions even if no options are present.</p>
<p><b>ncselector_plane</b> will return the <b>ncplane</b> on which the widget is drawn.</p>
<p>While the <b>ncselector</b> can be driven entirely by client code, input can be run through <b>ncselector_offer_input</b> to take advantage of common controls. It will handle the up and down arrows, along with PageUp and PageDown. If the mouse is enabled, the mouse scrollwheel and mouse clicks on the scroll arrows will be handled.</p>
<p><b>ncselector_destroy</b> destroys the backing <b>ncplane</b>, as does <b>ncselector_create</b> in the event of any error.</p>
<p>As no flags exist, the <b>flags</b> option ought always be 0.</p> <h2>RETURN VALUES</h2>
<p><b>ncselector_create</b> returns <b>NULL</b> on an error, in which case the passed <b>ncplane</b> is destroyed.</p>
<p><b>ncselector_selected</b> returns a reference to the <b>option</b> part of the selected <b>ncselector_item</b>. If there are no items, it returns <b>NULL</b>.</p>
<p><b>ncselector_previtem</b> and <b>ncselector_nextitem</b> return references to the <b>option</b> part of the newly-selected <b>ncselector_item</b>. If there are no items, they return <b>NULL</b>.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_input(3)</b>, <b>notcurses_multiselector(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_stdplane(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>

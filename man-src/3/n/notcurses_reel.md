---
title: "notcurses_reel(3)"
name: "notcurses_reel"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_reel/"
description: "notcurses_reel – high-level widget for hierarchical data"
---

<p>notcurses_reel – high-level widget for hierarchical data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>#define NCREEL_OPTION_INFINITESCROLL 0x0001
#define NCREEL_OPTION_CIRCULAR       0x0002
struct ncreel;
struct ncplane;
struct nctablet;
typedef struct ncreel_options {
  // notcurses can draw a border around the ncreel, and also
  // around the component tablets. inhibit borders by setting all
  // valid bits in the masks. partially inhibit borders by setting
  // individual bits in the masks. the appropriate attr and pair
  // values will be used to style the borders. focused and
  // non-focused tablets can have different styles. you can instead
  // draw your own borders, or forgo borders entirely.
  unsigned bordermask; // bitfield; 1s will not be drawn
  uint64_t borderchan; // attributes used for ncreel border
  unsigned tabletmask; // bitfield for tablet borders
  uint64_t tabletchan; // tablet border styling channel
  uint64_t focusedchan;// focused tablet border styling channel
  uint64_t flags;      // bitfield over NCREEL_OPTION_*
} ncreel_options;
    </pre> </dd>
</dl><pre><code>struct ncreel* ncreel_create(struct ncplane* nc, const ncreel_options* popts);
struct ncplane* ncreel_plane(struct ncreel* nr);
typedef int (tabletcb)(struct nctablet t, bool cliptop);
struct nctablet* ncreel_add(struct ncreel* nr, struct nctablet* after, struct nctablet* before, tabletcb cb, void* opaque);
int ncreel_tabletcount(const struct ncreel* nr);
int ncreel_del(struct ncreel* nr, struct nctablet* t);
int ncreel_redraw(struct ncreel* nr);
struct nctablet* ncreel_focused(struct ncreel* nr);
struct nctablet* ncreel_next(struct ncreel* nr);
struct nctablet* ncreel_prev(struct ncreel* nr);
bool ncreel_offer_input(struct ncreel* nr, const ncinput* ni);
void ncreel_destroy(struct ncreel* nr);
void* nctablet_userptr(struct nctablet* t);
struct ncplane* nctablet_plane(struct nctablet* t);</code></pre><h2>DESCRIPTION</h2>
<p>An <b>ncreel</b> is a widget for display and manipulation of hierarchical data, intended to make effective use of the display area while supporting keyboards, mice, and haptic interfaces. A series of <b>nctablet</b>s are ordered on a virtual cylinder; the tablets can grow and shrink freely. Moving among the tablets &quot;spins&quot; the cylinder. <b>ncreel</b>s support optional borders around the reel and/or tablets.</p>
<p><b>ncreel_redraw</b> arranges the tablets, invoking the <b>tabletcb</b> defined by each. It will invoke the callbacks of only those tablets currently visible. This function ought be called whenever the data within a tablet need be refreshed. The return value of this callback is the number of lines drawn into the <b>ncplane</b>. The tablet will be grown or shrunk as necessary to reflect this return value.</p>
<p>Unless the reel is devoid of tablets, there is always a &quot;focused&quot; tablet (the first tablet added to an empty reel becomes focused). The focused tablet can change via <b>ncreel_next</b> and <b>ncreel_prev</b>. If <b>ncreel_del</b> is called on the focused tablet, and at least one other tablet remains, some tablet receives the focus.</p>
<p>Calling functions which change the reel, including <b>ncreel_next</b>, <b>ncreel_prev</b>, <b>ncreel_del</b>, and <b>ncreel_add</b>, implicitly calls <b>ncreel_redraw</b>. This behavior <b>must not be relied upon</b>, as it is likely to go away.</p> <h3>LAYOUT</h3>
<p>When the user invokes <b>ncreel_redraw</b>, Notcurses can't assume it knows the size of any tablets--one or more might have changed since the last draw. Only after a callback does <b>ncreel_redraw</b> know how many rows a tablet will occupy.</p>
<p>A redraw operation starts with the focused tablet. Its callback is invoked with a plane as large as the reel, i.e. the focused tablet can occupy the entire reel, to the exclusion of any other tablets. The focused tablet will be kept where it was, if possible; growth might force it to move. There is now one tablet locked into place, and zero, one, or two areas of empty space. Tablets are successively lain out in these spaces until the reel is filled.</p>
<p>In general, if the reel is not full, tablets will be drawn towards the top, but this ought not be relied on.</p> <h3>THE TABLET CALLBACK</h3>
<p>The tablet callback (of type <b>tabletcb</b>) is called with an <b>ncplane</b> and a <b>bool</b>. The callback function ought not rely on the absolute position of the plane, as it might be moved. The <b>bool</b> indicates whether the plane ought be filled in from the bottom, or from the top (this is only meaningful if the plane is insufficiently large to contain all the tablet's available data). The callback ought not resize the plane (it will be resized following return). The callback must return the number of rows used (it is perfectly valid to use zero rows), or a negative number if there was an error.</p>
<p>Returning more rows than the plane has available is an error.</p> <h2>RETURN VALUES</h2>
<p><b>ncreel_focused</b>, <b>ncreel_prev</b>, and <b>ncreel_next</b> all return the focused tablet, unless no tablets exist, in which case they return <b>NULL</b>.</p>
<p><b>ncreel_add</b> returns the newly-added <b>nctablet</b>.</p> <h2>BUGS</h2>
<p>I can't decide whether to require the user to explicitly call <b>ncreel_redraw</b>. Doing so means changes can be batched up without a redraw, but it also makes things more complicated for both me and the user.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_input(3)</b>, <b>notcurses_plane(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>

---
title: "SoCallbackList(3)"
name: "socallbacklist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socallbacklist/"
description: "SoCallbackList – manages a list of callback functions and associated data"
---

<p>SoCallbackList – manages a list of callback functions and associated data</p> <h2>INHERITS FROM</h2>
<p>SoCallbackList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/misc/SoCallbackList.h&gt;
typedef void SoCallbackListCB(void *userData, void *callbackData)</code></pre><p>Methods from class SoCallbackList:</p><pre><code>SoCallbackList()
~SoCallbackList()
void addCallback(SoCallbackListCB *f, void *userData = NULL)
void removeCallback(SoCallbackListCB *f, void *userData = NULL)
void clearCallbacks()
int getNumCallbacks() const
void invokeCallbacks(void *callbackData)</code></pre><h2>DESCRIPTION</h2>
<p>This class manages a list of callback functions and user data. The user can add a callback function to the list, along with user data. When the callback is invoked, it is passed this user data, along with callback data specified by the invoking routine. The type of this callback data is determined by the invoking routine.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoCallbackList</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>~SoCallbackList</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addCallback</b><b>(SoCallbackListCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeCallback</b><b>(SoCallbackListCB *f, void *userData = NULL)</b> <br/> <br/> Adds a function to or removes a function from the list of callback functions.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>clearCallbacks</b><b>()</b> <br/> <br/> Clears all callback functions from the list.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getNumCallbacks</b><b>() const</b> <br/> <br/> Returns the number of callback functions in the list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>invokeCallbacks</b><b>(void *callbackData)</b> <br/> <br/> Invokes each callback function in the list, passing each function the user data supplied when they were registered here, and <b>callbackData</b>, the callback-specific data supplied by the caller.</p>

---
title: "amtape(8)"
name: "amtape"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amtape/"
description: "amtape – Control Amanda changers"
---

<p>amtape – Control Amanda changers</p> <h2>SYNOPSIS</h2>
<pre><code>amtape [-o configoption...] config subcommand [subcommand_options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Amtape</b> is the command-line interface to Amanda's tape changers (<b><a href="/docs/linux/man/7-amanda-changers/">amanda-changers</a></b>(7)) and to the taperscan algorithm (<b><a href="/docs/linux/man/7-amanda-taperscan/">amanda-taperscan</a></b>(7)).</p>
<p>Tape changers maintain a notion of the <i>current</i> slot for each configuration. This may or may not correspond to an actual physical state of the device, but is used by some taperscan algorithms to minimize searching through the slots.</p>
<p>Amtape uses the default changer. To use a different changer, use the config override option, e.g., <b>-otpchanger=otherchanger</b>.</p> <h2>SUBCOMMANDS</h2>
<p><b>create</b></p>
<p>Call the changer create method, it create the vtape root dirtectory or the s3 bucket.</p>
<p><b>label</b> <i>label</i></p>
<p>Search for and load the Amanda tape with label [label], also setting the current slot.</p>
<p><b>slot</b> <i>slot</i> [<b>drive</b> <i>drive</i>]</p>
<p>Load the volume in the given slot, also setting the current slot. The slot names <b>current</b>, <b>next</b>, <b>first</b>, and <b>last</b> have special meaning.</p>
<p><b>current</b></p>
<p>Shorthand for <b>slot</b> current.</p>
<p><b>inventory</b></p>
<p>Show the contents of all slots, based on the changer's cached metadata. This is a quick operation as it does not load or unload any volumes, but is not supported by all changers.</p>
<p><b>show</b> [slots]</p>
<p>Show the contents of all slots (or listed slots) by loading each slot and reading its label. This can be very slow. The slots arguments is of the form 1,3-5,7.</p>
<p><b>reset</b></p>
<p>Reset the changer to a known state. This subcommand is intended to clear any unknown and potentially incorrect state the changer may have stored.</p>
<p><b>eject</b> [<i>drive</i>]</p>
<p>Eject the tape currently in the drive. This only applies to some changers. Specify a drive (by drive number) if more than one drive is available.</p>
<p><b>clean</b> [<i>drive</i>]</p>
<p>If a cleaning tape is defined for the changer, used it to clean the specified drive. The [drive] is optional if the changer only has one drive.</p>
<p><b>sync-catalog</b></p>
<p>sync the catalog with a device that support it,</p>
<p><b>taper</b></p>
<p>Run the taperscan algorithm (see <b><a href="/docs/linux/man/7-amanda-taperscan/">amanda-taperscan</a></b>(7)), displaying information about the progress of the scan.</p>
<p><b>update</b> [what]</p>
<p>Update changer state. Consult <b><a href="/docs/linux/man/7-amanda-changers/">amanda-changers</a></b>(7) for changer-specific details on the format of what.</p>
<p><b>verify</b></p>
<p>Verify the changer is correctly configured. Can be useful for chg-robot and chg-ndmp.</p>
<p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/7-amanda-changers/">amanda-changers</a></b>(7), <b><a href="/docs/linux/man/7-amanda-taperscan/">amanda-taperscan</a></b>(7), <b><a href="/docs/linux/man/7-amanda-devices/">amanda-devices</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>

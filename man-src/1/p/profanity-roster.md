---
title: "profanity-roster(1)"
name: "profanity-roster"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-roster/"
description: "/roster – the Profanity /roster command."
---

<p>/roster – the Profanity /roster command.</p>
 <h2>DESCRIPTION</h2>
<p>Manage your roster, and roster display settings. Passing no arguments lists all contacts in your roster.</p>
 <h2>SYNOPSIS</h2>
<p>/roster</p><p>/roster online</p><p>/roster show [offline|resource|presence|status|empty|priority|contacts|rooms]</p><p>/roster hide [offline|resource|presence|status|empty|priority|contacts|rooms]</p><p>/roster by group|presence|none</p><p>/roster count unread|items|off</p><p>/roster count zero on|off</p><p>/roster color on|off</p><p>/roster order name|presence</p><p>/roster unread before|after|off</p><p>/roster room char &lt;char&gt;|none</p><p>/roster room private char &lt;char&gt;|none</p><p>/roster room position first|last</p><p>/roster room by service|none</p><p>/roster room order name|unread</p><p>/roster room unread before|after|off</p><p>/roster room title bookmark|jid|localpart|name</p><p>/roster private room|group|off</p><p>/roster private char &lt;char&gt;|none</p><p>/roster header char &lt;char&gt;|none</p><p>/roster presence indent &lt;indent&gt;</p><p>/roster contact char &lt;char&gt;|none</p><p>/roster contact indent &lt;indent&gt;</p><p>/roster resource char &lt;char&gt;|none</p><p>/roster resource indent &lt;indent&gt;</p><p>/roster resource join on|off</p><p>/roster size &lt;percent&gt;</p><p>/roster wrap on|off</p><p>/roster add &lt;jid&gt; [&lt;nick&gt;]</p><p>/roster remove &lt;contact&gt;</p><p>/roster remove_all contacts</p><p>/roster nick &lt;jid&gt; &lt;nick&gt;</p><p>/roster clearnick &lt;jid&gt;</p><p>/roster group</p><p>/roster group show &lt;group&gt;</p><p>/roster group add &lt;group&gt; &lt;contat&gt;</p><p>/roster group remove &lt;group&gt; &lt;contact&gt;</p><h2>ARGUMENTS</h2>
<p><b>online</b></p>
<p>Show all online contacts in console.</p>
<p><b>show</b></p>
<p>Show the roster panel.</p>
<p><b>show offline</b></p>
<p>Show offline contacts in roster panel.</p>
<p><b>show resource</b></p>
<p>Show contact's connected resources in roster panel.</p>
<p><b>show presence</b></p>
<p>Show contact's presence in roster panel.</p>
<p><b>show status</b></p>
<p>Show contact's status message in roster panel.</p>
<p><b>show empty</b></p>
<p>Show empty groups in roster panel.</p>
<p><b>show priority</b></p>
<p>Show resource priority in roster panel.</p>
<p><b>show contacts</b></p>
<p>Show contacts in roster panel.</p>
<p><b>show rooms</b></p>
<p>Show chat rooms in roster panel.</p>
<p><b>hide</b></p>
<p>Hide the roster panel.</p>
<p><b>hide offline</b></p>
<p>Hide offline contacts in roster panel.</p>
<p><b>hide resource</b></p>
<p>Hide contact's connected resources in roster panel.</p>
<p><b>hide presence</b></p>
<p>Hide contact's presence in roster panel.</p>
<p><b>hide status</b></p>
<p>Hide contact's status message in roster panel.</p>
<p><b>hide empty</b></p>
<p>Hide empty groups in roster panel.</p>
<p><b>hide priority</b></p>
<p>Hide resource priority in roster panel.</p>
<p><b>hide contacts</b></p>
<p>Hide contacts in roster panel.</p>
<p><b>hide rooms</b></p>
<p>Hide chat rooms in roster panel.</p>
<p><b>by group</b></p>
<p>Group contacts in roster panel by roster group.</p>
<p><b>by presence</b></p>
<p>Group contacts in roster panel by presence.</p>
<p><b>by none</b></p>
<p>No grouping in roster panel.</p>
<p><b>count unread</b></p>
<p>Show unread message count with roster headers.</p>
<p><b>count items</b></p>
<p>Show item count with roster headers.</p>
<p><b>count off</b></p>
<p>Do not show any count with roster headers.</p>
<p><b>count zero on</b></p>
<p>Show roster header count when 0.</p>
<p><b>count zero off</b></p>
<p>Hide roster header count when 0.</p>
<p><b>color on</b></p>
<p>Enable generated color names (XEP-0392)</p>
<p><b>color off</b></p>
<p>Disable generated color names (XEP-0392)</p>
<p><b>order name</b></p>
<p>Order roster contacts by name only.</p>
<p><b>order presence</b></p>
<p>Order roster contacts by presence, and then by name.</p>
<p><b>unread before</b></p>
<p>Show unread message count before contact.</p>
<p><b>unread after</b></p>
<p>Show unread message count after contact.</p>
<p><b>unread off</b></p>
<p>Do not show unread message count for contacts.</p>
<p><b>room char &lt;char&gt;</b></p>
<p>Prefix rooms with specified character.</p>
<p><b>room char none</b></p>
<p>Remove room character prefix.</p>
<p><b>room private char &lt;char&gt;</b></p>
<p>Prefix private room chat with specified character when displayed with room.</p>
<p><b>room private char none</b></p>
<p>Remove private room chat character prefix when displayed with room.</p>
<p><b>room position first</b></p>
<p>Show rooms first in roster.</p>
<p><b>room position last</b></p>
<p>Show rooms last in roster.</p>
<p><b>room by service</b></p>
<p>Group rooms by chat service.</p>
<p><b>room by none</b></p>
<p>Do not group rooms.</p>
<p><b>room order name</b></p>
<p>Order rooms by name.</p>
<p><b>room order unread</b></p>
<p>Order rooms by unread messages, and then by name.</p>
<p><b>room unread before</b></p>
<p>Show unread message count before room.</p>
<p><b>room unread after</b></p>
<p>Show unread message count after room.</p>
<p><b>room unread off</b></p>
<p>Do not show unread message count for rooms.</p>
<p><b>room title bookmark|jid|localpart|name</b></p>
<p>Display the bookmark name, JID, JID localpart, or room name as the roster title for MUCs.</p>
<p><b>private room</b></p>
<p>Show room private chats with the room.</p>
<p><b>private group</b></p>
<p>Show room private chats as a separate roster group.</p>
<p><b>private off</b></p>
<p>Do not show room private chats.</p>
<p><b>private char &lt;char&gt;</b></p>
<p>Prefix private room chats with specified character when displayed in separate group.</p>
<p><b>private char none</b></p>
<p>Remove private room chat character prefix.</p>
<p><b>header char &lt;char&gt;</b></p>
<p>Prefix roster headers with specified character.</p>
<p><b>header char none</b></p>
<p>Remove roster header character prefix.</p>
<p><b>contact char &lt;char&gt;</b></p>
<p>Prefix roster contacts with specified character.</p>
<p><b>contact char none</b></p>
<p>Remove roster contact character prefix.</p>
<p><b>contact indent &lt;indent&gt;</b></p>
<p>Indent contact line by &lt;indent&gt; spaces (0 to 10).</p>
<p><b>resource char &lt;char&gt;</b></p>
<p>Prefix roster resources with specified character.</p>
<p><b>resource char none</b></p>
<p>Remove roster resource character prefix.</p>
<p><b>resource indent &lt;indent&gt;</b></p>
<p>Indent resource line by &lt;indent&gt; spaces (0 to 10).</p>
<p><b>resource join on|off</b></p>
<p>Join resource with previous line when only one available resource.</p>
<p><b>presence indent &lt;indent&gt;</b></p>
<p>Indent presence line by &lt;indent&gt; spaces (-1 to 10), a value of -1 will show presence on the previous line.</p>
<p><b>size &lt;percent&gt;</b></p>
<p>Percentage of the screen taken up by the roster (1-99).</p>
<p><b>wrap on|off</b></p>
<p>Enable or disable line wrapping in roster panel.</p>
<p><b>add &lt;jid&gt; [&lt;nick&gt;]</b></p>
<p>Add a new item to the roster.</p>
<p><b>remove &lt;jid&gt;</b></p>
<p>Removes an item from the roster.</p>
<p><b>remove_all contacts</b></p>
<p>Remove all items from roster.</p>
<p><b>nick &lt;jid&gt; &lt;nick&gt;</b></p>
<p>Change a contacts nickname.</p>
<p><b>clearnick &lt;jid&gt;</b></p>
<p>Removes the current nickname.</p>
<p><b>group show &lt;group&gt;</b></p>
<p>List all roster items in a group.</p>
<p><b>group add &lt;group&gt; &lt;contact&gt;</b></p>
<p>Add a contact to a group.</p>
<p><b>group remove &lt;group&gt; &lt;contact&gt;</b></p>
<p>Remove a contact from a group.</p>
 <h2>EXAMPLES</h2>
<p>/roster</p>

<p>/roster add odin@valhalla.edda</p>

<p>/roster add odin@valhalla.edda Allfather</p>

<p>/roster remove loki@ownserver.org</p>

<p>/roster nick odin@valhalla.edda &quot;All Father&quot;</p>

<p>/roster clearnick thor@valhalla.edda</p>

<p>/roster size 15</p>

<p>/roster group</p>

<p>/roster group show friends</p>

<p>/roster group add friends fenris@ownserver.org</p>

<p>/roster group add family Brother</p>

<p>/roster group remove colleagues boss@work.com</p>

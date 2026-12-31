---
title: "xmdroptransfer(3)"
name: "xmdroptransfer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdroptransfer/"
description: "XmDropTransfer – The DropTransfer widget class \"XmDropSite\" \"widget class\" \"DropTransfer\""
---

<p><b>XmDropTransfer</b> – The DropTransfer widget class &quot;XmDropSite&quot; &quot;widget class&quot; &quot;DropTransfer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>DropTransfer provides a set of resources that identifies the procedures and associated information required by the toolkit in order to process and complete a drop transaction. Clients should not explicitly create a DropTransfer widget. Instead, a client initiates a transfer by calling <b>XmDropTransferStart</b>, which initializes and returns a DropTransfer widget. If this function is called within an <b>XmNdropProc</b> callback, the actual transfers are initiated after the callback returns. Even if no data needs to be transferred, <b>XmDropTransferStart</b> needs to be called (typically with no arguments, or just setting <b>XmNtransferStatus</b>) to finish the drag and drop transaction.</p>
<p>The <b>XmNdropTransfers</b> resource specifies a transfer list that describes the requested target types for the source data. A transfer list is an array of <b>XmDropTransferEntryRec</b> structures, each of which identifies a target type. The transfer list is analogous to the MULTIPLE selections capability defined in the <i>Inter-Client Communication Conventions Manual</i> (ICCCM).</p>
<p>The DropTransfer resource, <b>XmNtransferProc</b>, specifies a transfer procedure of type XtSelectionCallbackProc that delivers the requested selection data. This procedure operates in conjunction with the underlying Xt selection capabilities and is called for each target in the transfer list. Additional target types can be requested after a transfer is initiated by calling the <b>XmDropTransferAdd</b> function.</p> <h3>Structures</h3>
<p>An <b>XmDropTransferEntry</b> is a pointer to the following structure of type <b>XmDropTransferEntryRec</b>, which identifies a selection target associated with a given drop transaction:</p>

<pre>typedef struct
{
        XtPointer       <i>client_data</i><b>;</b>
<b>        Atom</b> <i>target</i><b>;</b>
<b>} XmDropTransferEntryRec, *XmDropTransferEntry;</b></pre>
<dl> 
<dt><i>client_data</i></dt> 
<dd>Specifies any additional information required by this selection target</dd> 
<dt><i>target</i></dt> 
<dd>Specifies a selection target associated with the drop operation</dd>
</dl> <h3>Classes</h3>
<p>DropTransfer inherits behavior and a resource from <b>Object</b>.</p>
<p>The class pointer is <b>xmDropTransferObjectClass</b>.</p>
<p>The class name is <b>XmDropTransfer</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmDropTransfer Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropTransfers</td> <td style="border-right-style: solid;">XmCDropTransfers</td> <td style="border-right-style: solid;">XmDropTransferEntryRec *</td> <td style="border-right-style: solid;">NULL</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNincremental</td> <td style="border-right-style: solid;">XmCIncremental</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnumDropTransfers</td> <td style="border-right-style: solid;">XmCNumDropTransfers</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtransferProc</td> <td style="border-right-style: solid;">XmCTransferProc</td> <td style="border-right-style: solid;">XtSelectionCallbackProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtransferStatus</td> <td style="border-right-style: solid;">XmCTransferStatus</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmTRANSFER_SUCCESS</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNdropTransfers</b></dt> 
<dd>Specifies the address of an array of drop transfer entry records. The drop transfer is complete when all the entries in the list have been processed.</dd> 
<dt><b>XmNincremental</b></dt> 
<dd>Specifies a Boolean value that indicates whether the transfer on the receiver side uses the Xt incremental selection transfer mechanism described in <i>X Toolkit Intrinsics—C Language Interface</i>. If the value is True, the receiver uses incremental transfer; if the value is False, the receiver uses atomic transfer.</dd> 
<dt><b>XmNnumDropTransfers</b></dt> 
<dd>Specifies the number of entries in <b>XmNdropTransfers</b>. If this resource is set to 0 at any time, the transfer is considered complete. The value of <b>XmNtransferStatus</b> determines the completion handshaking process.</dd> 
<dt><b>XmNtransferProc</b></dt> 
<dd>Specifies a procedure of type <b>XtSelectionCallbackProc</b> that delivers the requested selection values. The <i>widget</i> argument passed to this procedure is the DropTransfer widget. The selection atom passed is _MOTIF_DROP. For additional information on selection callback procedures, see <i>X</i> <i>Toolkit Intrinsics—C Language Interface</i>.</dd> 
<dt><b>XmNtransferStatus</b></dt> 
<dd>Specifies the current status of the drop transfer. The client updates this value when the transfer ends and communicates the value to the initiator. The possible values are</dd>
</dl> <dl> 
<dt><b>XmTRANSFER_SUCCESS</b></dt> 
<dd>The transfer succeeded.</dd> 
<dt><b>XmTRANSFER_FAILURE</b></dt> 
<dd>The transfer failed.</dd>
</dl> <h3>Inherited Resources</h3>
<p>DropTransfer inherits behavior and a resource from <b>Object</b>. For a complete description of this resource, refer to the <b>Object</b> reference page.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Object Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-object/">Object</a></b>(3), <b><a href="/docs/linux/man/3-xmdisplay/">XmDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3), <b><a href="/docs/linux/man/3-xmdragicon/">XmDragIcon</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3), <b><a href="/docs/linux/man/3-xmdroptransferadd/">XmDropTransferAdd</a></b>(3), and <b><a href="/docs/linux/man/3-xmdroptransferstart/">XmDropTransferStart</a></b>(3).</p>

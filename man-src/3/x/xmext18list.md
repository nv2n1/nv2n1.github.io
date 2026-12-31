---
title: "xmext18list(3)"
name: "xmext18list"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmext18list/"
description: "XmExt18List – The Internationalized Extended List widget"
---

<p>XmExt18List – The Internationalized Extended List widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Ext18List.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This widget contains a multi-column list with headers along the top and a search area along the bottom. The list has scrollbars along the right and bottom edges that allow vertical and horizontal scrolling both by column and by pixel. The portion of the list data that is currently visible can be altered by scrollbar actions, widget resource setting and the redisplay of the list data after a string search has been successful. The sorting of elements within a particular column is also supported. To sort the list by the elements in a given column, select the column's title.</p>
<p>To search for a particular string in the list, type the string value to be searched for in the list's associated text field and then press the &quot;Find&quot; pushbutton. The search for the string begins in the currently selected row, after the location of the previously searched for string, or at the first column and first row if there is no column selected. If the string is not found in that row, then the search continues through all rows after and then before, the currently selected row. If the string is found, the display of the list is adjusted to make the string visible. If the string was not found, or if the string is visible, the application will issue a warning beep.</p>
<p>Pointer button one allows the user to select a row or a column for sorting. The callbacks on the doubleClickCallback list are called when the user double clicks pointer button one. If the list data can contain a row pixmap to display at the extreme left of the row.</p> <h2>Normal Resources</h2>
<table> <tr> <td>Name</td> <td>Class</td> <td>Type</td> <td>Default</td> </tr> <tr> <td>columnTitles</td> <td>ColumnTitles</td> <td>String *</td> <td>NULL</td> </tr> <tr> <td>doubleClickCallback</td> <td>Callback</td> <td>Callback</td> <td>NULL</td> </tr> <tr> <td>entryData</td> <td>EntryData</td> <td>Xm18RowInfo*</td> <td>NULL</td> </tr> <tr> <td>findLabel</td> <td>XmString</td> <td>XmString</td> <td>Find</td> </tr> <tr> <td>firstColumn</td> <td>FirstLocation</td> <td>short</td> <td>0</td> </tr> <tr> <td>firstColumnPixmaps</td> <td>FirstColumnPixmaps</td> <td>Boolean</td> <td>False</td> </tr> <tr> <td>firstRow</td> <td>FirstLocation</td> <td>short</td> <td>0</td> </tr> <tr> <td>fontList</td> <td>FontList</td> <td>FontList</td> <td>&quot;fixed&quot;</td> </tr> <tr> <td>height</td> <td>Dimension</td> <td>VerticalDimension</td> <td>300</td> </tr> <tr> <td>numColumns</td> <td>NumColumns</td> <td>short</td> <td>0</td> </tr> <tr> <td>numRows</td> <td>NumRows</td> <td>short</td> <td>0</td> </tr> <tr> <td>selectedColumn</td> <td>SelectedColumn</td> <td>short</td> <td>0</td> </tr> <tr> <td>selectionPolicy</td> <td>SelectionPolicy</td> <td>SelectionPolicy</td> <td>XmEXTENDED_</td> </tr> <tr> <td></td> <td></td> <td></td> <td>SELECT</td> </tr> <tr> <td>showFind</td> <td>boolean</td> <td>boolean</td> <td>True</td> </tr> <tr> <td>singleSelection</td> <td>Callback</td> <td>Callback</td> <td>NULL</td> </tr> <tr> <td>sortFunctions</td> <td>Function</td> <td>Function</td> <td>NULL</td> </tr> <tr> <td>title</td> <td>Title</td> <td>String</td> <td>name of </td> </tr> <tr> <td></td> <td></td> <td></td> <td>widget</td> </tr> <tr> <td>width</td> <td>Dimension</td> <td>Horizontal</td> <td>Dimension</td> </tr>
</table>
<p>All resource names begin with XmN and all resource class names begin with XmC.</p> <h2>columnTitles</h2>
<p>This is an array of length numColumns of strings displayed at the top of each column. The data is allocated and maintained by the client.</p> <h2>doubleClickCallback</h2>
<p>All routines in this list will be called whenever the user double clicks on a row in the list.</p> <h2>entryData</h2>
<p>This resource is the data associated with each row in the list. The data is an array of Xm18RowInfo structures of length numRows allocated by the client. The data is allocated and maintained by the client. The Xm18RowInfo structure is defined below.</p> <h2>findLabel</h2>
<p>The label to be shown on the find button.</p> <h2>firstColumn</h2>
<p>This resource allows the client to adjust the current view of the list data to have a new top left column location. When setting this resource, firstRow should also be updated.</p> <h2>firstColumnPixmaps</h2>
<p>This resource specifies that the pixmap stored in the row info structure should be used instead of Xm18RowInfo values[0]. If pixmaps are present, the rows may be dragged by pressing on the pixmap with pointer button three. If this resource is True, then values[0] is never referenced. If False, then the Xm18RowInfo data pixmap is never referenced.</p> <h2>firstRow</h2>
<p>This resource allows the client to adjust the current view of the list data to have a new top left row location. When setting this resource, firstColumn should also be updated.</p> <h2>fontList</h2>
<p>This is an OSF/Motif style font list. The first font in this list will be used to display all text in the Extended List widget. The Extended List widget currently supports only one font.</p> <h2>height</h2>
<p>This is the overall height value assigned to the Extended List widget. Modifying this resource will affect scrollbar size and location.</p>  <h2>numRows</h2>
<p>These resources specify the number of columns and rows the widget expects to display. These resources are used as the maximum indices for many of the other resources in this widget. Care should be taken when modifying these resources to ensure that the other values have also been modified.</p> <h2>selectedColumn</h2>
<p>This is the index of the currently selected column. This also the column by which the list is being sorted.</p> <h2>selectionPolicy</h2>
<p>Defines the interpretation of the select action. This resource can have the values XmSINGLE_SELECT or XmEXTENDED_SELECT. Other values result in undefined behavior.</p> <h2>showFind</h2>
<p>This boolean manages and unmanages the find button</p> <h2>singleSelectionCallback</h2>
<p>All routines in this list will be called whenever the user clicks on a line in the list. A pointer to the Xm18RowInfo structure corresponding to the line selected is passed as call_data. If in extended select mode the value of call_data is undefined.</p> <h2>sortFunctions</h2>
<p>This is an array of functions, one for each column, called to determine the ordering of the rows in the column, similar to qsort.</p> <h2>title</h2>
<p>This is the title that is displayed at the top of the Extended List widget. If this value is NULL, the title area will not be shown.</p> <h2>width</h2>
<p>This is the overall width value assigned to the Extended List widget. Modifying this resource will affect scrollbar size and location.</p> <h2>Specifying Children Resources</h2>
<p>The Extended List widget is composed of many simple widgets. In order to achieve full functionality of the Toolkit, it is sometimes desirable to set attribute values directly on those widgets. The widget ids of the sub-widgets can be obtained by using the XtNameToWidget() function provided by the Xt Intrinsics.</p>

<p>XmExt18List &lt;named by application&gt;</p>
<p>	XmLabel title</p>
<p>	XmScrollbar vertBar</p>
<p>	XmScrollBar horizBar</p>
<p>	XmFrame frame</p>
<p>		XmPushButton find</p>
<p>		XmText findText</p>
 <h2>Using the Resource Database</h2>
<p>The Extended List widget is actually a collection of pieces. It provides the geometry layout for the collection as well as tying together the pieces to form a consistent package. Many of the resources that are documented as being part of the Extended List widget are really part of the internal list sub-component. The Extended List widget will pass these values through to the proper child when they are set at time of creation or with XtSetValues or XtGetValues. However, when setting a resource via the resource database you must use either the name of the child or the general specification (*) rather than the specific one (.).</p> <h2>The Xm18RowInfo Structure</h2>
<p>The Xm18RowInfo structure is used to contain the entryData associated with each Row in the Extended List.</p>

<p>typedef struct _Xm18RowInfo{</p>
<p>/*</p>
<p> <br/> * Used by the IList widget</p>
<p> <br/> */</p>
<p>	String * values;	/* The array of column strings */</p>
<p>	Pixmap pixmap;	/* mini-icon pixmaps. */</p>
<p>	Boolean selected;	/* row selected. */</p>
<p>	/*</p>
<p>	 * Provided for the convenience of the application programmer</p>
<p>	 */</p>
<p>	short * sort_id;</p>
<p>	XtPointer data;</p>
<p>	/*</p>
<p>	 * Private to the Extended List widget (do not modify these)</p>
<p>	 */</p>
<p>	short pix_width;	/* of the pixmap. */</p>
<p>	short pix_height;	/* of the pixmap. */</p>
<p>	short pix_depth;	/* of the pixmap. */</p>
<p>	Boolean old_sel_state;</p>
<p>} Xm18RowInfo;</p>

<p>values	This is an array of strings of length numColumns which represents the strings displayed in each column of this row. The data is allocated and maintained by the client. If firstColumnPixmaps is True, then value[0] is never referenced.</p>
<p>pixmap	This is the pixmap displayed to the left of this row. If firstColumnPixmaps is True then this value is never referenced and mayn remain unset. If no pixmap is desired for this row, even though firstColumnPixmaps is True, set the value of pixmap to None. Color pixmaps may be used.</p>
<p>sort_id	This is provided for the convenience of the client and is expected to be used as a sort index for this row. One value should be specified for each column of the row. See &quot;sortFunctions&quot; below for details.</p>
<p>data	This is provided for the convenience of the client and may be used for any purpose. It is intended to be used as an identifier for the object pointed to by this row</p>
<p>selected	This value is True if this row is selected; may be set by the application.</p>
<p>Neither sort_id nor data are used by the Extended List widget; they exist solely for the convenience of the programmer.</p> <h2>Translations and Actions</h2>
<p>The following are the default translation bindings used by the icon button:</p>

<table> <tr> <td>~Ctrl ~Shift &lt;Btn1Down&gt;:</td> <td>ButtonDown()</td> </tr> <tr> <td>Ctrl ~Shift &lt;Btn1Down&gt;:</td> <td>ButtonDown(Toggle)</td> </tr> <tr> <td>~Ctrl Shift &lt;Btn1Down&gt;:</td> <td>ButtonDown(Extend)</td> </tr> <tr> <td>Button1 &lt;Motion&gt;:</td> <td>Motion()</td> </tr> <tr> <td>&lt;Btn1Up&gt;:</td> <td>ButtonUpOrLeave()</td> </tr>
</table>
<p>The following actions are supported by the icon button:</p> <h2>ButtonDown(type)</h2>
<p>Processes a button press action that may begin with either a select or a double click. The type argument can be either Toggle or Extend. These values determine which mode of an extended select will be initiated on this button event. Consult the OSF/Motif Style Guide for details.</p> <h2>Motion()</h2>
<p>Processes motion events to allow the selection region to be modified when in extended selection mode. It is assumed that this action is called between a ButtonDown() and ButtonUpOrLeave() action.</p> <h2>ButtonUpOrLeave()</h2>
<p>Cleans up after ButtonDown() and Motion().</p> <h2>Callback Routines</h2>
<p>All procedures on the Extended List's singleSelectionCallback and doubleClickCallback lists will have a pointer to a Xm18RowInfo structure passed to them in the call_data field. This structure is defined above.</p>
<p>Note: if a single SelectionCallback is registered on an extended list in extended_se- lect_mode, the value of call_data is undefined.</p>

<p>void (callback)(Widget w, XtPointer client_data, XtPointer call_data)</p>
<p>w	the Extended List widget</p>
<p>client_data	the client data specified by the application</p>
<p>call_data	a pointer to an Xm18RowInfo structure corrsponding the the row selected</p>
 <h2>Sort Function</h2>
<p>typedef int (Xm18SortFunction) (short column, Xm18RowInfo * row1, Xm18RowInfo * row2);</p>
<p>column	the column currently being sorted</p>
<p>row1, row2	the two rows being compared. The return value must be an integer less than, equal to, or greater than 0, depending on whether the first argument is less than, equal to, or greater than the second.</p>
  <h2>XmExt18ListGetSelectedRows</h2>
<p>Xm18RowInfo ** XmExt18ListGetSelectedRows (Widget w)</p>
<p>w		extended list widget</p>
<p>Use the XmExt18ListGetSelectedRows function to find the rows that currently are selected in an extended list. The Xm18RowInfo ** returned by this function contains a NULL terminated array of Xm18RowInfo pointers. The calling routine is responsible for freeing the returned pointer with XtFree(). The function will return NULL if no elements are selected.</p> <h2>XmCreateExtended18List</h2>
<p>Widget XmCreateExtended18List(Widget parent, String name, 			 ArgList args, Cardinal num_args)</p>
<p>parent		parent of the extended list widget to be 		created <br/> name		name of the extended list widget to be 		created <br/> args		arguments to pass to XtCreateWidget for the 		extended list <br/> num_args	number of arguments passed</p>
<p>This convenience routine simply takes the passed parameters and calls XtCreateWidget, returning the widget created.</p> <h2>XmExt18ListUnselectAllItems</h2>
<p>void XmExt18ListUnselectAllItems( Widget w )</p>
<p>w		the extended list widget to be modified</p>
<p>Unselects all rows of the passed extended list widget and returns nothing.</p> <h2>XmExt18ListUnselectItem</h2>
<p>void XmExt18ListUnselectItem(Widget w, Xm18RowInfo *row_info)</p>
<p>w		extended list widget <br/> row_info	pointer to the row which is to be 		unselected.</p>
<p>Unselects the row designated by row_info of the passed extended list widget w</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1992 by Integrated Computer Solutions, Inc.</p>

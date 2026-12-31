---
title: "xbaematrix(3)"
name: "xbaematrix"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xbaematrix/"
description: "XbaeMatrix – The Bellcore Application Environment (BAE) XbaeMatrix widget class."
---

<p>XbaeMatrix – The Bellcore Application Environment (BAE) XbaeMatrix widget class.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xbae/Matrix.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>XbaeMatrix</b> presents an editable array of string data to the user in a scrollable grid-like format similar to a spreadsheet. Non editable pixmaps can also be displayed on the matrix. The rows and columns of the Matrix may optionally be labeled. Also, a number of fixed leading or trailing rows or columns may be specified - these behave similarly to the labels. While <b>XbaeMatrix</b> looks and acts like a grid of <b>XmText</b> widgets, it actually contains only one <b>XmText</b>. This means that <b>XbaeMatrix</b> widgets with hundreds or thousands of rows have much less overhead than they would if they used an <b>XmText</b> for each cell.</p>
<p>Clicking on a cell with <b>Button1</b> will edit the cell. While a cell is being edited, <b>Tab</b> and <b>Shift-Tab</b> will edit the cell to the right or left respectively. The <b>osfUp</b> and <b>osfDown</b> keys will edit the cell above or below. <b>Ctrl-Tab</b> and <b>Shift-Ctrl-Tab will traverse out of the Matrix and</b> into the next or previous tab groups.</p>
<p>The <b>osfCancel</b> key will cancel any edits made to a cell. The <b>osfActivate</b> key will commit any edits made to a cell and store them in the Matrix. When traversing from another tab group into the Matrix, the focus will go to whichever cell is currently being edited. If no cells are being edited, then the upper left most visible non-fixed cell will be edited.</p>
<p>The column sizes may be dynamically resized by pressing the Shift-Button2 combination when over a column boundary, similar to the behaviour of some popular spreadsheets. After a column has been resized in this manner, the <b>XbaeMatrix</b> calls the callbacks on the <b>XmNresizeColumnCallback</b> callback list for post processing.</p>
<p>If the Matrix is resized until it is too small to display all of the cells in a given dimension, then it will display a ScrollBar for that dimension. The horizontal ScrollBar will scroll the cells and column labels, but not the row labels, fixed columns or trailing fixed columns. The vertical ScrollBar will scroll the cells and row labels, but not the column labels, fixed rows or trailing fixed rows.</p>
<p>For the application programmer, <b>XbaeMatrix</b> provides callbacks to assist in data validation. The callbacks on the <b>XmNmodifyVerifyCallback</b> callback list are called before text is inserted into, or deleted from, a cell. This callback list can be used to force user input to match a certain pattern (e.g. a date format). Similarly, the <b>XmNvalueChangedCallback</b> is called after text is inserted or deleted.</p>
<p>When a cell is edited (by clicking on it or tabbing into it), the <b>XmNleaveCellCallback</b> callbacks are called for the previous cell being edited, if any. The application can verify the data entered in that cell and disallow editing of the new cell if the data is invalid. If the data was valid, then the <b>XmNenterCellCallback</b> callbacks for the new cell are called. These callbacks can be used to specify the editability of the new cell.</p>
<p>The <b>XmNtraverseCellCallback</b> callbacks are also called when the user attempts to edit a new cell and when the matrix gains or looses focus. This allows the application to override the default traversal behavior of <b>XbaeMatrix</b>.</p>
<p>The <b>XmNdefaultActionCallback</b> is provided to allow a double click action in a cell to perform some function.</p>
<p>Motif's Drag and Drop functionality can be achieved via the <b>XmNprocessDragCallback</b>.</p>
<p>For large amounts of data, the overhead of assigning data to the widget can be avoided using the <b>XmNdrawCellCallback</b>. This callback also allows user defined pixmaps to be placed in a certain cell. When using this callback, data for string fields can be written back to the application by using the <b>XmNwriteCellCallback</b>.</p> <h2>Classes</h2>
<p><b>XbaeMatrix</b> inherits behavior and resources from the <b>Core</b>, <b>Composite</b>, <b>Constraint</b>, and <b>XmManager</b> widget classes. <br/> The class pointer is <b>xbaeMatrixWidgetClass</b>. <br/> The class name is <b>XbaeMatrix</b>.</p> <h2>New Resources</h2>
<p>The following table lists the new resources defined by <b>XbaeMatrix</b>. The codes in the ``Access'' column indicate whether the given resource can be set at creation time (C), or set by using XtSetValues (S), or retrieved by using XtGetValues (G).</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td colspan="5" style="text-align: center;">XbaeMatrix Resource Set</td> </tr> <tr style="border-bottom-style: double;"> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNallowColumnResize</td> <td style="border-right-style: solid;">XmCAllowResize</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNallowRowResize</td> <td style="border-right-style: solid;">XmCAllowResize</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNaltRowCount</td> <td style="border-right-style: solid;">XmCAltRowCount</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">1</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNboldLabels</td> <td style="border-right-style: solid;">XmCBoldLabels</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNbuttonLabels</td> <td style="border-right-style: solid;">XmCButtonLabels</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNbuttonLabelBackground</td> <td style="border-right-style: solid;">XmCColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcalcCursorPosition</td> <td style="border-right-style: solid;">XmCCalcCursorPosition</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcellBackgrounds</td> <td style="border-right-style: solid;">XmCColors</td> <td style="border-right-style: solid;">PixelTable</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcellHighlightThickness</td> <td style="border-right-style: solid;">XmCHighlightThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcellMarginHeight</td> <td style="border-right-style: solid;">XmCMarginHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcellMarginWidth</td> <td style="border-right-style: solid;">XmCMarginWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcellShadowThickness</td> <td style="border-right-style: solid;">XmCShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">2</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcellShadowType</td> <td style="border-right-style: solid;">XmCShadowType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmSHADOW_OUT</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcellShadowTypes</td> <td style="border-right-style: solid;">XmCCellShadowTypes</td> <td style="border-right-style: solid;">unsigned char **</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcellUserData</td> <td style="border-right-style: solid;">XmCCellUserData</td> <td style="border-right-style: solid;">XtPointer **</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNclipWindow</td> <td style="border-right-style: solid;">XmCClipWindow</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcells</td> <td style="border-right-style: solid;">XmCCells</td> <td style="border-right-style: solid;">CellTable</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolors</td> <td style="border-right-style: solid;">XmCColors</td> <td style="border-right-style: solid;">PixelTable</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnAlignments</td> <td style="border-right-style: solid;">XmCAlignments</td> <td style="border-right-style: solid;">AlignmentArray</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnButtonLabels</td> <td style="border-right-style: solid;">XmCButtonLabels</td> <td style="border-right-style: solid;">BooleanArray</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnLabelAlignments</td> <td style="border-right-style: solid;">XmCAlignments</td> <td style="border-right-style: solid;">AlignmentArray</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnLabelColor</td> <td style="border-right-style: solid;">XmCColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnLabels</td> <td style="border-right-style: solid;">XmCLabels</td> <td style="border-right-style: solid;">StringArray</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnMaxLengths</td> <td style="border-right-style: solid;">XmCColumnMaxLengths</td> <td style="border-right-style: solid;">MaxLengthArray</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnShadowTypes</td> <td style="border-right-style: solid;">XmCShadowTypes</td> <td style="border-right-style: solid;">unsigned char *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnUserData</td> <td style="border-right-style: solid;">XmCUserDatas</td> <td style="border-right-style: solid;">XtPointer *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnWidthInPixels</td> <td style="border-right-style: solid;">XmCColumnWidthInPixels</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumnWidths</td> <td style="border-right-style: solid;">XmCColumnWidths</td> <td style="border-right-style: solid;">WidthArray</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolumns</td> <td style="border-right-style: solid;">XmCColumns</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNdefaultActionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNdoubleClickInterval</td> <td style="border-right-style: solid;">XmCDoubleClickInterval</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNdrawCellCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNenterCellCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNevenRowBackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNfill</td> <td style="border-right-style: solid;">XmCFill</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNhorzFill</td> <td style="border-right-style: solid;">XmCHorzFill</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNvertFill</td> <td style="border-right-style: solid;">XmCVertFill</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNfixedColumns</td> <td style="border-right-style: solid;">XmCFixedColumns</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNfixedRows</td> <td style="border-right-style: solid;">XmCFixedRows</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNfontList</td> <td style="border-right-style: solid;">XmCFontList</td> <td style="border-right-style: solid;">FontList</td> <td style="border-right-style: solid;">fixed</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNgridLineColor</td> <td style="border-right-style: solid;">XmCColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNgridType</td> <td style="border-right-style: solid;">XmCGridType</td> <td style="border-right-style: solid;">GridType</td> <td style="border-right-style: solid;">XmGRID_CELL_LINE</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="5" style="text-align: center;">XbaeMatrix Resource Set (continued)</td> </tr> <tr style="border-bottom-style: double;"> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNhighlightedCells</td> <td style="border-right-style: solid;">XmCHighlightedCells</td> <td style="border-right-style: solid;">HighlightTable *</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNhorizontalScrollBar</td> <td style="border-right-style: solid;">XmCHorizontalScrollBar</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNhorizontalScrollBarDisplayPolicy</td> <td style="border-right-style: solid;">XmCMatrixScrollBarDisplayPolicy</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmDISPLAY_AS_NEEDED</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNlabelActivateCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNlabelFont</td> <td style="border-right-style: solid;">XmCFontList</td> <td style="border-right-style: solid;">FontList</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNleaveCellCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNleftColumn</td> <td style="border-right-style: solid;">XmCLeftColumn</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNmodifyVerifyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNmultiLineCell</td> <td style="border-right-style: solid;">XmCMultiLineCell</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNnonFixedDetachedLeft</td> <td style="border-right-style: solid;">XmCNonFixedDetachedLeft</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNnonFixedDetachedTop</td> <td style="border-right-style: solid;">XmCNonFixedDetachedTop</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNoddRowBackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNprocessDragCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrenderTable</td> <td style="border-right-style: solid;">XmCRenderTable</td> <td style="border-right-style: solid;">RenderTable</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNresizeCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNresizeColumnCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNreverseSelect</td> <td style="border-right-style: solid;">XmCReverseSelect</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrowButtonLabels</td> <td style="border-right-style: solid;">XmCButtonLabels</td> <td style="border-right-style: solid;">BooleanArray</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrowHeightInPixels</td> <td style="border-right-style: solid;">XmCRowHeightInPixels</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrowHeights</td> <td style="border-right-style: solid;">XmCColumnWidths</td> <td style="border-right-style: solid;">WidthArray</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrowLabelAlignment</td> <td style="border-right-style: solid;">XmCAlignment</td> <td style="border-right-style: solid;">Alignment</td> <td style="border-right-style: solid;">XmALIGNMENT_END</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrowLabelColor</td> <td style="border-right-style: solid;">XmCColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrowLabelWidth</td> <td style="border-right-style: solid;">XmCRowLabelWidth</td> <td style="border-right-style: solid;">Short</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrowLabels</td> <td style="border-right-style: solid;">XmCLabels</td> <td style="border-right-style: solid;">StringArray</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrowShadowTypes</td> <td style="border-right-style: solid;">XmCShadowTypes</td> <td style="border-right-style: solid;">unsigned char *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrowUserData</td> <td style="border-right-style: solid;">XmCUserDatas</td> <td style="border-right-style: solid;">XtPointer *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNrows</td> <td style="border-right-style: solid;">XmCRows</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNscrollBarPlacement</td> <td style="border-right-style: solid;">XmCScrollBarPlacement</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmBOTTOM_RIGHT</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNselectCellCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNselectScrollVisible</td> <td style="border-right-style: solid;">XmCSelectScrollVisible</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNselectedBackground</td> <td style="border-right-style: solid;">XmCColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNselectedCells</td> <td style="border-right-style: solid;">XmCSelectedCells</td> <td style="border-right-style: solid;">BooleanTable</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNselectedForeground</td> <td style="border-right-style: solid;">XmCColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNshadowType</td> <td style="border-right-style: solid;">XmCShadowType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmSHADOW_IN</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNshowArrows</td> <td style="border-right-style: solid;">XmCShowArrows</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNspace</td> <td style="border-right-style: solid;">XmCSpace</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic </td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtextBackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXEL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtextBackgroundIsCell</td> <td style="border-right-style: solid;">XmCTextBackgroundIsCell</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtextField</td> <td style="border-right-style: solid;">XmCTextField</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtextShadowThickness</td> <td style="border-right-style: solid;">XmCTextShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtextTranslations</td> <td style="border-right-style: solid;">XmCTranslations</td> <td style="border-right-style: solid;">TranslationTable</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtopRow</td> <td style="border-right-style: solid;">XmCTopRow</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtrackcellCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtrailingAttachedBottom</td> <td style="border-right-style: solid;">XmCTrailingAttachedBottom</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtrailingAttachedRight</td> <td style="border-right-style: solid;">XmCTrailingAttachedRight</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtrailingFixedColumns</td> <td style="border-right-style: solid;">XmCTrailingFixedColumns</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtrailingFixedRows</td> <td style="border-right-style: solid;">XmCTrailingFixedRows</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtraverseCellCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtraverseFixedCells</td> <td style="border-right-style: solid;">XmCTraverseFixedCells</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td colspan="5" style="text-align: center;">XbaeMatrix Resource Set (continued)</td> </tr> <tr style="border-bottom-style: double;"> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNuseXbaeInput</td> <td style="border-right-style: solid;">XmCUseXbaeInput</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNvalueChangedCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNverticalScrollBar</td> <td style="border-right-style: solid;">XmCVerticalScrollBar</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNverticalScrollBarDisplayPolicy</td> <td style="border-right-style: solid;">XmCMatrixScrollBarDisplayPolicy</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmDISPLAY_AS_NEEDED</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNvisibleColumns</td> <td style="border-right-style: solid;">XmCVisibleColumns</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNvisibleRows</td> <td style="border-right-style: solid;">XmCVisibleRows</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNwrapType</td> <td style="border-right-style: solid;">XmCWrapType</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">XbaeWrapNone</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNwriteCellCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">Callback</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNxmColumnLabels</td> <td style="border-right-style: solid;">XmCXmLabels</td> <td style="border-right-style: solid;">XmString *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNxmRowLabels</td> <td style="border-right-style: solid;">XmCXmLabels</td> <td style="border-right-style: solid;">XmString *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr>
</table>
<p>This resource cannot be specified in a resource file</p>
<dl> 
<dt><b>XmNallowColumnResize</b></dt> 
<dd>If True, allows the columns to be dynamically resized via the ResizeColumns() action. The default value is to allow column resizing.</dd> 
<dt><b>XmNallowRowResize</b></dt> 
<dd>If True, allows the rows to be dynamically resized via the ResizeRows() action. The default value is to allow row resizing.</dd> 
<dt><b>XmNaltRowCount</b></dt> 
<dd>Specifies the number of rows to use for each of the <b>XmNevenRowBackground</b> and <b>XmNoddRowBackround</b> colors. This resource is ignored if <b>XmNevenRowBackground</b> and <b>XmNoddRowBackround</b> are not used.</dd> 
<dt><b>XmNboldLabels</b></dt> 
<dd>Overstrikes the row and column labels to create a bold font appearance when True.</dd> 
<dt><b>XmNbuttonLabels</b></dt> 
<dd>When set to True, the labels will be drawn with a shadow around them similar to an <b>XmPushButton</b> widget. A ButtonPress event generated on the labels, when <b>XmNbuttonLabels</b> is True will cause the label to reverse the shadow and take on a pushed in appearance. A ButtonRelease event on the same label will invoke callbacks on the <b>XmNlabelActivateCallback</b>, list. The default value is False.</dd> 
<dt><b>XmNbuttonLabelBackground</b></dt> 
<dd>Specifies a Pixel value in which to draw the <b>XmNbuttonLabels</b>.</dd> 
<dt><b>XmNcalcCursorPosition</b></dt> 
<dd>If set to True, the insertion position on the text field is calculated with respect to where the pointer was clicked in the cell. The default value is False. The insertion position will be overridden if the <i>position</i> member of the <b>XbaeEnterCellCallbackStruct</b> is set to a valid position.</dd> 
<dt><b>XmNcellBackgrounds</b></dt> 
<dd>Points to an array of pointers to rows. Each row is an array of Pixel values, one for each column in that row. This data structure is the same as that for <b>XmNcells</b>, except each entry is a Pixel instead of a String. The background of a cell will be drawn in the color specified for that cell. If <b>XmNcellBackgrounds</b> is <small>NULL,</small> backgrounds will be drawn using the color specified by <b>XmNbackground</b>. This resource is copied. <b>XmNcellBackgrounds may be specified in a resource file but due to the</b> two dimensional nature of the <b>XbaeMatrix</b> widget, it must be done by terminating each line with a \n character. If the <b>XbaeMatrix widget had</b> <b>XmNrows</b> set to 5 and <b>XmNcolumns</b> set to 5, <b>XmNcellBackgrounds</b> would be specified as:  <table> <tr> <td>*mw.cellBackgrounds:</td> <td>blue, white, blue, white, blue\n\ </td> </tr> <tr> <td></td> <td>white, blue, white, blue, white\n\ </td> </tr> <tr> <td></td> <td>blue, white, blue, white, blue\n\ </td> </tr> <tr> <td></td> <td>white, blue, white, blue, white\n\ </td> </tr> <tr> <td></td> <td>blue, white, blue, white, blue\n</td> </tr> </table> Care must be taken when specifying these values in a resource file as an incorrect format can produce undesirable results.</dd> 
<dt><b>XmNcellHighlightThickness</b></dt> 
<dd>Specifies the <b>XmNhighlightThickness</b> resource of the <b>XmText</b> cell edit widget. This resource is also used to compute the size of each cell. See the description of <b>XmNhighlightThickness</b> in <b>XmText(3X)</b>.</dd> 
<dt><b>XmNcellMarginHeight</b></dt> 
<dd>Specifies the <b>XmNmarginHeight</b> resource of the <b>XmText</b> widget. This resource is also used to compute the size of each cell. See the description of <b>XmNmarginHeight</b> in <b>XmText(3X)</b>.</dd> 
<dt><b>XmNcellMarginWidth</b></dt> 
<dd>Specifies the <b>XmNmarginWidth</b> resource of the <b>XmText</b> cell edit widget. This resource is also used to compute the size of each cell. See the description of <b>XmNmarginWidth</b> in <b>XmText(3X)</b>.</dd> 
<dt><b>XmNcellShadowThickness</b></dt> 
<dd>Specifies the <b>XmNshadowThickness</b> resource of the <b>XmText</b> cell edit widget. This resource is also used to compute the size of each cell. See the description of <b>XmNshadowThickness</b> in <b>XmText(3X)</b>.</dd> 
<dt><b>XmNcellShadowType</b></dt> 
<dd>Specifies the type of shadow drawn around each cell. Possible values for this resource are <b>XmSHADOW_OUT</b>, <b>XmSHADOW_IN</b>, <b>XmSHADOW_ETCHED_OUT</b>, and <b>XmSHADOW_ETCHED_IN</b>. The default shadow type is <b>XmSHADOW_OUT</b>.</dd> 
<dt><b>XmNcellShadowTypes</b></dt> 
<dd>Specifies on a per cell basis, the <b>XmNcellShadowType</b>. Values for the resource are the same as for <b>XmNcellShadowType</b>. This resource is copied.</dd> 
<dt><b>XmNcellUserData</b></dt> 
<dd>Points to an array of pointers to individual user defined data areas associated with each cell. The data should be set using <b>XbaeMatrixSetCellUserData()</b> and retrieved using <b>XbaeMatrixGetCellUserData()</b>. This resource cannot be specified in a resource file and is copied.</dd> 
<dt><b>XmNcells</b></dt> 
<dd>Points to an array of pointers to rows. Each row is an array of String, one for each column in that row. For example, the cells for a 2x3 Matrix could be set up as follows:  <table> <tr> <td colspan="4">String rows[2][3] =</td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td>&quot;00&quot;,</td> <td>&quot;01&quot;,</td> <td>&quot;02&quot;,</td> </tr> <tr> <td></td> <td>&quot;10&quot;,</td> <td>&quot;11&quot;,</td> <td>&quot;12&quot;</td> </tr> <tr> <td>};</td> </tr> </table> <table> <tr> <td></td> <td>String *cells[2];</td> </tr> <tr> <td></td> <td>cells[0] = &amp;rows[0][0];</td> </tr> <tr> <td></td> <td>cells[1] = &amp;rows[1][0];</td> </tr> </table> <p>Now cells could be used as the <b>XmNcells</b> resource. If <b>XmNcells</b> is <small>NULL,</small> <b>XbaeMatrix</b> will <b>not</b> generate an internal table of empty Strings. This implies that if <b>XmNcells</b> is <b>NULL</b>, no cells have been set. This resource is copied. See the discussion in <b>XmNcellBackgrounds</b> for how to specify <b>XmNcells</b> in a resource file.</p> </dd> 
<dt><b>XmNclipWindow</b></dt> 
<dd>The widget ID of the clip window. The clip window is the widget that contains the non-fixed region of cells. This resource can not be set to a new value.</dd> 
<dt><b>XmNcolors</b></dt> 
<dd>Points to an array of pointers to rows. Each row is an array of Pixel values, one for each column in that row. This data structure is the same as that for <b>XmNcells</b>, except each entry is a Pixel instead of a String. The text in a cell will be drawn in the color specified for that cell. If <b>XmNcolors</b> is <small>NULL,</small> text will be drawn using the color specified by <b>XmNforeground</b>. This resource is copied. See the discussion in <b>XmNcellBackgrounds</b> for how to specify <b>XmNcolors</b> in a resource file.</dd> 
<dt><b>XmNcolumnAlignments</b></dt> 
<dd>Points to an array of alignments (unsigned char), one for each column. Each element can be one of <b>XmALIGNMENT_BEGINNING</b>, <b>XmALIGNMENT_CENTER</b> or <b>XmALIGNMENT_END</b>. This specifies the alignment of the text or pixmap in each cell of that column. See the description of <b>XmNalignment</b> for <b>XmLabel(3X)</b>. If <b>XmNcolumnAlignments</b> is <small>NULL,</small> each column will default to <b>XmALIGNMENT_BEGINNING</b>. This resource is copied.</dd> 
<dt><b>XmNcolumnButtonLabels</b></dt> 
<dd>An array of Booleans that tells the <b>XbaeMatrix</b> which column labels should be drawn as a button. Each Boolean can be specified as a Boolean string or integer. In order to use this resource, <b>XmNbuttonLabels</b> should be set to False.</dd> 
<dt><b>XmNcolumnLabelAlignments</b></dt> 
<dd>Points to an array of alignments (unsigned char), one for each column label. Each element can be one of <b>XmALIGNMENT_BEGINNING,</b> <b>XmALIGNMENT_CENTER</b> or <b>XmALIGNMENT_END</b>. This specifies the alignment of the text of each column label. See the description of <b>XmNalignment</b> for <b>XmLabel(3X)</b>. If <b>XmNcolumnLabelAlignments</b> is <small>NULL,</small> each column label will default to <b>XmALIGNMENT_BEGINNING</b>. This resource is copied.</dd> 
<dt><b>XmNcolumnLabelColor</b></dt> 
<dd>Specifies a Pixel value in which to draw the <b>XmNcolumnLabels</b>.</dd> 
<dt><b>XmNcolumnLabels</b></dt> 
<dd>Points to an array of Strings to be drawn above each column. Each String may have embedded newline characters, in which case the label will be drawn on multiple lines. If there is a <b>XmNxmColumnLabels</b> defined for this coluumn it will be displayed in place of the <b>XmNcolumnLabels.</b> If <b>XmNcolumnLabels</b> and <b>XmNxmColumnLabels</b> are <small>NULL,</small> no labels will be drawn. This resource is copied.</dd> 
<dt><b>XmNcolumnMaxLengths</b></dt> 
<dd>Points to an array of int, one for each column. These specify the maximum length of a String which can be entered in the cells in that column. See the description of the <b>XmText(3X) XmNmaxLength</b> resource. If <b>XmNcolumnMaxLengths</b> is <small>NULL</small> or an element of the array is equal to 0, then the corresponding width from <b>XmNcolumnWidths</b> is used. This resource is copied.</dd> 
<dt><b>XmNcolumnShadowTypes</b></dt> 
<dd>Specifies on a per column basis, the <b>XmNcellShadowType</b>. Values for the resource are the same as for <b>XmNcellShadowType</b>. This resource is copied.</dd> 
<dt><b>XmNcolumnUserData</b></dt> 
<dd>Points to a user defined data area associated with a particular column. The data should be set using <b>XbaeMatrixSetColumnUserData()</b> and retrieved using <b>XbaeMatrixGetColumnUserData()</b>. This resource cannot be specified in a resource file.</dd> 
<dt><b>XmNcolumnWidthInPixels</b></dt> 
<dd>Specifies whether the elements of <b>XmNcolumnWidths</b> are measured in pixels or characters.</dd> 
<dt><b>XmNcolumnWidths</b></dt> 
<dd>Points to an array of short, one for each column. These specify the visible width of the cells in each column. See the description of the <b>XmText(3X) XmNcolumns</b> resource. This resource is copied.</dd> 
<dt><b>XmNcolumns</b></dt> 
<dd>Specifies the total number of columns of cells. <b>XmNcolumns</b> must be at least one. If the number of columns is changed via XtSetValues, then <b>XmNcolumnMaxLengths</b> must change or be <small>NULL,</small> <b>XmNcolumnLabels</b> must change or be <small>NULL,</small> <b>XmNcolumnAlignments</b> must change or be <small>NULL</small> and <b>XmNcolumnLabelAlignments</b> must change or be <small>NULL.</small> The preferred way to dynamically change the number of columns is to use <b>XbaeMatrixAddColumns()</b> or <b>XbaeMatrixDeleteColumns()</b>.</dd> 
<dt><b>XmNdefaultActionCallback</b></dt> 
<dd>Specifies a list of callbacks to be called when a double click occurs in a cell. A pointer to an <b>XbaeMatrixDefaultActionCallbackStruct</b> is passed to the callbacks. Events are reported to the cell in which the double click occurs regardless of whether or not a callback exists. This callback is called by the DefaultAction() action and is NULL by default. The <b>XmNdefaultActionCallback</b> is ideal for popping up a dialog or other window when a double click occurs.</dd> 
<dt><b>XmNdoubleClickInterval</b></dt> 
<dd>Specifies the amount of time between mouse clicks before it is considered a double click. A double click is defined to be the time between the release of the mouse button and subsequent press in the same cell. The default value is inherited from the display.</dd> 
<dt><b>XmNdrawCellCallback</b></dt> 
<dd>Specifies a list of callbacks to be called when a cell needs to be drawn. A pointer to an <b>XbaeMatrixDrawCellCallbackStruct</b> is passed to the callbacks. The application can specify what to put in a cell by modifying the callback struct's data fields. When the application callback returns to the widget code, the type field will determine what the widget draws on the screen. If the value is <b>XbaeString</b>, then the regular string drawing function for the widget will be called with the value the applicaton assigned to the string field in the struct. If the value is <b>XbaeStringFree</b> the widget also calls <b>XtFree</b> on the string when it is not needed anymore. Else, if the value is <b>XbaePixmap</b>, the widget will do an <b>XCopyPlane()</b>, in the case of a single plane bitmap, or <b>XCopyArea()</b>, in the case of a color pixmap. The width and height of cell is passed in the struct so the application can know how big to make the pixmap. In no case will a copy of the string or the pixmap value be made. The widget also uses the <b>XmNcolumnAlignments</b> resource to determine the horizontal alignment of the Pixmap. To have an editable array of data when the <b>XmNdrawCellCallback</b> is used and the cell is of type XbaeString or XbaeStringFree, use the <b>XmNwriteCellCallback</b>.</dd> 
<dt><b>XmNenterCellCallback</b></dt> 
<dd>Specifies a list of callbacks to be called immediately before a cell is to be edited. This callback list is called by the EditCell() action. A pointer to an <b>XbaeMatrixEnterCellCallbackStruct</b> is passed to the callbacks. The application can specify the editability of specific cells using this callback list as well as specifying configuration options for the <b>XmText</b>.</dd> 
<dt><b>XmNevenRowBackground</b></dt> 
<dd>Specifies a background cell Pixel value to use on even rows. This allows the matrix to look like computer paper. For wider bands of color, increase the size of <b>XmNaltRowCount</b>.</dd> 
<dt><b>XmNfill</b></dt> 
<dd>If True, controls whether the matrix should fill all of its available space when additional space if available, or if it should simply size itself as large as necessary, regardless of any additional available space.</dd> 
<dt><b>XmNhorzFill</b></dt> 
<dd>If True, controls whether the matrix should highlight available space on the right of the selected cell(s) when the selected cell(s) are in the last column of the matrix.</dd> 
<dt><b>XmNvertFill</b></dt> 
<dd>If True, controls whether the matrix should highlight available space below the selected cell(s) when the selected cell(s) are in the last row of the Matrix.</dd> 
<dt><b>XmNfixedColumns</b></dt> 
<dd>Specifies the number of leading columns (starting from the left column) which should not be horizontally scrollable. <b>XmNfixedColumns</b> must be less than <b>XmNcolumns</b>-<b>XmNtrailingFixedColumns</b>. Cells in fixed columns are not editable unless <b>XmNtraverseFixedCells</b> is set to True.</dd> 
<dt><b>XmNfixedRows</b></dt> 
<dd>Specifies the number of leading rows (starting from the top row) which should not be vertically scrollable. <b>XmNfixedRows</b> must be less than <b>XmNrows</b>-<b>XmNtrailingFixedRows</b>. Cells in fixed rows are not editable unless <b>XmNtraverseFixedCells</b> is set to True.</dd> 
<dt><b>XmNfontList</b></dt> 
<dd>If the value of <b>XmNrenderTable</b> is NULL this resource specifies the font list to be used for the text displayed in the cells and the <b>XmText</b> cell edit widget. See <b>XmFontListCreate(3X)</b> to create a font list. This resource is copied. The preferred way of specifying a font for the table is in a resource file. <p>When drawing a cell, the matrix uses the first entry with the tag <b>XmFONTLIST_DEFAULT_TAG</b> if no tag has been set on the cell using <b>XbaeMatrixSetCellTag.</b> If a tag has been set on the cell the first entry with a matching tag is used.</p> </dd> 
<dt><b>XmNgridLineColor</b></dt> 
<dd>Specifies the color in which the grid line should be drawn if <b>XmNgridType</b> is set to <b>XmGRID_CELL_LINE</b>, <b>XmGRID_ROW_LINE</b> or <b>XmGRID_COLUMN_LINE</b>. The default is that of <b>XmNforeground</b>.</dd> 
<dt><b>XmNgridType</b></dt> 
<dd>Sets the way the matrix grid is drawn. The grid types available include <b>XmGRID_NONE</b>, <b>XmGRID_CELL_LINE</b>, <b>XmGRID_CELL_SHADOW</b>, <b>XmGRID_ROW_LINE</b>, <b>XmGRID_ROW_SHADOW</b>, <b>XmGRID_COLUMN_LINE</b> and <b>XmGRID_COLUMN_SHADOW</b>. All of the grid types vary the way the shadow or line is drawn around the cell. <b>XmGRID_ROW_LINE</b>, <b>XmGRID_ROW_SHADOW</b>, <b>XmGRID_COLUMN_LINE</b>, and <b>XmGRID_COLUMN_SHADOW</b> only draw a border around the rows and columns, giving a more tabular rather than spreadsheet appearance. The default is <b>XmGRID_CELL_LINE</b> which draws a solid line around the cells.</dd> 
<dt><b>XmNhighlightedCells</b></dt> 
<dd>Points to an array of pointers to rows. Each row is an array of unsigned char values, one for each column in that row. This data structure is the same as that for <b>XmNcells</b>, except each entry is an unsigned char instead of a String. Each entry in the array will have a value that is either <b>HighlightNone</b>, <b>HighlightCell</b>, <b>HighlightRow</b>, <b>HighlightColumn</b>, <b>HighlightOther</b> or the bitwise OR of those values, depending on the value of <b>XmNgridType</b> and which call was used to highlight the cell. A cell will be drawn as highlighted if the corresponding unsigned char does not have the value <b>HighlightNone</b>. If <b>XmNhighlightedCells</b> is <small>NULL,</small> <b>XbaeMatrix</b> then no cells have been highlighted. This resource is copied, and cannot be specified in a resource file.</dd> 
<dt><b>XmNhorizontalScrollBar</b></dt> 
<dd>The widget ID of the horizontal <b>XmScrollBar</b>. This resource exists only for those applications that need to tie another scrollbar to the matrix's for synchronized scrolling. This resource can not be set to a new value.</dd> 
<dt><b>XmNhorizontalScrollBarDisplayPolicy</b></dt> 
<dd>Determines when to display a horizontal scrollbar in the matrix. Possible values are <b>XmDISPLAY_NONE</b>, which makes the matrix never display the scrollbar, <b>XmDISPLAY_AS_NEEDED</b>, which makes the matrix display the scrollbar when the list is too large, and <b>XmDISPLAY_STATIC</b>, which makes the matrix always display the scrollbar.</dd> 
<dt><b>XmNlabelFont</b></dt> 
<dd>If the value of <b>XmNrenderTable</b> is NULL this resource specifies the font list to be used for the text displayed in row and column labels. If <b>XmNlabelFont</b> is not specified, the value of <b>XmNfontList</b> is used for the label fonts. See <b>XmFontListCreate(3X)</b> to create a font list. This resource is copied. The preferred way of specifying a font for the labels is in a resource file. <p>When drawing a label, the matrix uses the first entry with the tag <b>XmFONTLIST_DEFAULT_TAG.</b></p>  </dd> 
<dt><b>XmNlabelActivateCallback</b></dt> 
<dd>Specifies a list of callbacks to be called after a button label has been pressed. A pointer to an <b>XbaeMatrixLabelActivateCallbackStruct</b> is passed to the callbacks on this list.</dd> 
<dt><b>XmNleaveCellCallback</b></dt> 
<dd>Specifies a list of callbacks to be called immediately after a cell has been edited. This callback list is called by the EditCell() and CommitEdit() actions. A pointer to an <b>XbaeMatrixLeaveCellCallbackStruct</b> is passed to the callbacks. The application can perform cell specific data checks using this callback list.</dd> 
<dt><b>XmNleftColumn</b></dt> 
<dd>Allows the programmer to specify the first non fixed column to appear on the leftmost side of the matrix. This resource compliments the <b>XmNtopRow</b> resource. See the discussion of <b>XmNtopRow</b> for more details.</dd> 
<dt><b>XmNmodifyVerifyCallback</b></dt> 
<dd>Specifies a list of callbacks to be called before text is deleted from or inserted into the <b>XmText</b> cell edit widget. A pointer to an <b>XbaeMatrixModifyVerifyCallbackStruct</b> is passed to the callbacks. See the description of the <b>XmText(3X) XmNmodifyVerifyCallback</b> resource.</dd> 
<dt><b>XmNmultiLineCell</b></dt> 
<dd>is a boolean (default False) which specifies whether the matrix displays more than one line of text in a cell, when appropriate.</dd> 
<dt><b>XmNnonFixedDetachedLeft</b></dt> 
<dd>Indicated that empty space should be displayed after the fixed rows. This resource only has effect when <b>XmNfill</b> is true and <b>XmNfixedRows</b> is greater than zero.</dd> 
<dt><b>XmNnonFixedDetachedTop</b></dt> 
<dd>Indicated that empty space should be displayed after the fixed columns. This resource only has effect when <b>XmNfill</b> is true and <b>XmNfixedColumns</b> is greater than zero.</dd> 
<dt><b>XmNoddRowBackground</b></dt> 
<dd>Specifies a background cell color to use on odd rows. This allows the matrix to look like computer paper. For wider bands of color, increase the size of <b>XmNaltRowCount</b>.</dd> 
<dt><b>XmNprocessDragCallback</b></dt> 
<dd>Specifies a list of callbacks to be called from the ProcessDrag() action A pointer to an <b>XbaeMatrixProcessDragCallbackStruct</b> will be passed to the callbacks. The application can use this callback list to perform particular processing during a drag.</dd> 
<dt><b>XmNrenderTable</b></dt> 
<dd>Specifies the render table used to derive a font set or a font to draw the text displayed in the cells, the <b>XmText</b> cell edit widget and the labels. <p>When drawing a cell, the matrix uses the first entry with the tag <b>_MOTIF_DEFAULT_LOCALE</b> if no tag has been set on the cell using <b>XbaeMatrixSetCellTag.</b> If a tag has been set on the cell the first entry with a matching tag is used.</p> <p>When drawing a label, the matrix uses the first entry with the tag &quot;labels&quot;. If there is no such entry the first entry with the tag <b>_MOTIF_DEFAULT_LOCALE</b> is used.</p>  </dd> 
<dt><b>XmNresizeCallback</b></dt> 
<dd>Specifies a list of callbacks to be called when the matrix is resized.</dd> 
<dt><b>XmNresizeColumnCallback</b></dt> 
<dd>Specifies a list of callbacks to be called when a column is dynamically resized by the user.</dd> 
<dt><b>XmNreverseSelect</b></dt> 
<dd>Overrides the default <b>XmNselectedForeground</b> and <b>XmNselectedBackground</b> and draws a selected cell in the colours specified by <b>XmNcellBackgrounds</b> and <b>XmNcolors</b> for the particular cell. If these values are not set then the default colours will be used.</dd> 
<dt><b>XmNrowButtonLabels</b></dt> 
<dd>An array of Booleans that tells the <b>XbaeMatrix</b> which row labels should be drawn as a button. Each Boolean can be specified as a Boolean string or integer. In order to use this resource, <b>XmNbuttonLabels</b> should be set to False.</dd> 
<dt><b>XmNrowLabelAlignment</b></dt> 
<dd>Specifies the alignment of the row labels. It can be one of <b>XmALIGNMENT_BEGINNING</b>, <b>XmALIGNMENT_CENTER</b> or <b>XmALIGNMENT_END</b>. See the description of <b>XmNalignment</b> for <b>XmLabel(3X)</b>. <b>XmNrowLabelAlignment</b> defaults to <b>XmALIGNMENT_END</b>.</dd> 
<dt><b>XmNrowLabelColor</b></dt> 
<dd>Specifies a Pixel value in which to draw the <b>XmNrowLabels</b>.</dd> 
<dt><b>XmNrowLabelWidth</b></dt> 
<dd>Specifies the width of the row labels. <b>XmNrowLabelWidth</b> defaults to the width of the longest row label.</dd> 
<dt><b>XmNrowLabels</b></dt> 
<dd>Points to an array of Strings to be drawn to the left of each row. Each String may have embedded newline characters, in which case the label will be drawn on multiple lines. If there is a <b>XmNxmRowLabels</b> defined for this row it will be displayed in place of the <b>XmNrowLabels.</b> If <b>XmNrowLabels</b> and <b>XmNxmRowLabels</b> are <small>NULL,</small> no labels will be drawn. This resource is copied.</dd> 
<dt><b>XmNrowHeightInPixels</b></dt> 
<dd>Specifies whether the elements of <b>XmNrowHeights</b> are measured in pixels or lines.</dd> 
<dt><b>XmNrowHeights</b></dt> 
<dd>Points to an array of short, one for each row. These specify the visible height of the cells in each row. This resource is copied.</dd> 
<dt><b>XmNrowShadowTypes</b></dt> 
<dd>Specifies on a per row basis, the <b>XmNcellShadowType</b>. Values for the resource are the same as for <b>XmNcellShadowType</b>. This resource is copied.</dd> 
<dt><b>XmNrowUserData</b></dt> 
<dd>Points to a user defined data area associated with a particular row. The data should be set using <b>XbaeMatrixSetRowUserData()</b> and retrieved using <b>XbaeMatrixGetRowUserData()</b>. This resource cannot be specified in a resource file.</dd> 
<dt><b>XmNrows</b></dt> 
<dd>Specifies the total number of rows of cells. <b>XmNrows</b> must be at least one. If the number of rows is changed via XtSetValues, then <b>XmNrowLabels</b> must change or be <small>NULL.</small> The preferred way to dynamically change the number of rows is to use <b>XbaeMatrixAddRows()</b> or <b>XbaeMatrixDeleteRows()</b>.</dd> 
<dt><b>XmNscrollBarPlacement</b></dt> 
<dd>Determines where the scrollbars will be drawn. See the discussion of <b>XmNscrollBarPlacement</b> in <b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a>(3)</b> for a complete discussion on this resource.</dd> 
<dt><b>XmNselectCellCallback</b></dt> 
<dd>Specifies a list of callbacks to be called from the SelectCell() action. A pointer to an <b>XbaeMatrixSelectCellCallbackStruct</b> will be passed to the callbacks. The application can use this callback list to perform selection/deselection of cells using the provided widget methods.</dd> 
<dt><b>XmNselectScrollVisible</b></dt> 
<dd>Specifies whether the matrix will scroll to make the selected cell visible. This flag is only checked when cells are selected programmatically, as when the user selects a cell with the mouse, it will already be visible.</dd> 
<dt><b>XmNselectedBackground</b></dt> 
<dd>Allows the background of selected cells in <b>XmNselectedCells</b> to be specified.</dd> 
<dt><b>XmNselectedCells</b></dt> 
<dd>Points to an array of pointers to rows. Each row is an array of Boolean values, one for each column in that row. This data structure is the same as that for <b>XmNcells</b>, except each entry is a Boolean instead of a String. A cell will be drawn as selected if the corresponding Boolean is True. If <b>XmNselectedCells</b> is <small>NULL,</small> then no cells have been selected. This resource is copied. It cannot be specified in a resource file.</dd> 
<dt><b>XmNselectedForeground</b></dt> 
<dd>Allows the foreground of selected cells in <b>XmNselectedCells</b> to be specified.</dd> 
<dt><b>XmNshadowType</b></dt> 
<dd>Specifies the type of shadow drawn around the border of the matrix. Possible values for this resource are <b>XmSHADOW_OUT</b>, <b>XmSHADOW_IN</b>, <b>XmSHADOW_ETCHED_OUT</b>, and <b>XmSHADOW_ETCHED_IN</b>. The default shadow type is XmSHADOW_OUT.</dd> 
<dt><b>XmNshowArrows</b></dt> 
<dd>Specifies whether arrows should be drawn when data in a cell has been obscured due to the value of <b>XmNcolumnWidths</b>.</dd> 
<dt><b>XmNspace</b></dt> 
<dd>Specifies the distance that separates the ScrollBars from the cell grid. The default value is 4 pixels.</dd> 
<dt><b>XmNtextBackground</b></dt> 
<dd>Specifies the background of the <b>XmText</b> cell edit widget. This can be used to make the <b>XmText</b> stand out against a uniformly colored matrix.</dd> 
<dt><b>XmNtextBackgroundIsCell</b></dt> 
<dd>Specifies if the background of the <b>XmText</b> cell edit widget defaults to the core background of the matrix or the background of the cell being edited when <b>XmNtextBackground</b> has the value <b>XmUNSPECIFIED_PIXEL.</b></dd> 
<dt><b>XmNtextField</b></dt> 
<dd>The widget ID of the <b>XmText</b>. This resource cannot be set to a new value.</dd> 
<dt><b>XmNtextShadowThickness</b></dt> 
<dd>Specifies the <b>XmNshadowThickness</b> of the <b>XmText</b>. Interesting effects can be achieved by setting the <b>XmNcellHighlightThickness</b> to 0 and replacing the highlight with an indented shadow.</dd> 
<dt><b>XmNtextTranslations</b></dt> 
<dd>Specifies the <b>XmNtranslations</b> resource of the <b>XmText</b> cell edit widget. See the description of <b>XmNtranslations</b> in <b>XmText(3X)</b>.</dd> 
<dt><b>XmNtopRow</b></dt> 
<dd>Specifies the row which should be displayed at the top of the non-fixed rows. <b>XmNtopRow</b> is specified relative to the first non-fixed row, so (XmNfixedRows + XmNtopRow) is the actual row number which will be moved to the top. If (XmNtopRow &gt; (XmNrows - (&lt;number of rows visible&gt; + XmNfixedRows), then the actual row which will be moved to the top is (XmNrows - (&lt;number of rows visible&gt; + XmNfixedRows).</dd> 
<dt><b>XmNtrackCellCallback</b></dt> 
<dd>specifies a list of callbacks to be called when the mouse pointer is being moved.</dd> 
<dt><b>XmNtrailingAttachedBottom</b></dt> 
<dd>Indicated that any trailing fixed rows should be attached to the bottom of the matrix. This resource only has effect when <b>XmNfill</b> is true and <b>XmNtrailingFixedRows</b> is greater than zero.</dd> 
<dt><b>XmNtrailingAttachedRight</b></dt> 
<dd>Indicated that any trailing fixed columns should be attached to the right of the matrix. This resource only has effect when <b>XmNfill</b> is true and <b>XmNtrailingFixedColumns</b> is greater than zero.</dd> 
<dt><b>XmNtrailingFixedColumns</b></dt> 
<dd>Specifies the number of trailing columns (starting from the right column) which should not be horizontally scrollable. <b>XmNtrailingFixedColumns</b> must be less than <b>XmNcolumns</b>-<b>XmNfixedColumns</b>. Cells in trailing fixed columns are not editable unless <b>XmNtraverseFixedCells</b> is set to True.</dd> 
<dt><b>XmNtrailingFixedRows</b></dt> 
<dd>Specifies the number of trailing rows (starting from the bottom row) which should not be vertically scrollable. <b>XmNtrailingFixedRows</b> must be less than <b>XmNrows</b>-<b>XmNfixedRows</b>. Cells in trailing fixed rows are not editable unless <b>XmNtraverseFixedCells</b> is set to True.</dd> 
<dt><b>XmNtraverseCellCallback</b></dt> 
<dd>Specifies a list of callbacks to be called before a new cell is edited. These callbacks are called by the EditCell() action and when <b>XbaeMatrix</b> receives or looses focus. A pointer to an <b>XbaeMatrixTraverseCellCallbackStruct</b> is passed to the callbacks. The application can specify the next cell which should be edited via this callback list, thereby performing custom traversal.</dd> 
<dt><b>XmNtraverseFixedCells</b></dt> 
<dd>If True, this resource allows fixed cells and columns to be edited. The default is to not allow fixed rows or columns to be edited.</dd> 
<dt><b>XmNuseXbaeInput</b></dt> 
<dd>This boolean value determines whether to use XbaeInput or XmTextField as the widget used for editing cells. Default is not to use XbaeInput.</dd> 
<dt><b>XmNvalueChangedCallback</b></dt> 
<dd>Specifies a list of callbacks to be called after text is deleted from or inserted into the <b>XmText</b> cell edit widget. A pointer to an <b>XbaeMatrixValueChangedCallbackStruct</b> is passed to the callbacks. See the description of the <b>XmText(3X) XmNvalueChangedCallback</b> resource.</dd> 
<dt><b>XmNverticalScrollBar</b></dt> 
<dd>The widget ID of the vertical <b>XmScrollBar</b>. This resource exists only for those applications that need to tie another scrollbar to the matrix's for synchronized scrolling. This resource can not be set to a new value.</dd> 
<dt><b>XmNverticalScrollBarDisplayPolicy</b></dt> 
<dd>Determines when to display a horizontal scrollbar in the matrix. Possible values and their effects are listed under <b>XmNhorizontalScrollBarDisplayPolicy</b>.</dd> 
<dt><b>XmNvisibleColumns</b></dt> 
<dd>Specifies the number of non-fixed columns which should be visible. The widget will request a size which will allow <b>XmNvisibleColumns</b> columns to be displayed. The programmer should take into allowance any <b>XmNfixedColumns</b> that are specified. This feature becomes even more apparent if the number of <b>XmNfixedColumns</b> changes at runtime as the value may need to be adjusted to avoid a warning.</dd> 
<dt><b>XmNvisibleRows</b></dt> 
<dd>Specifies the number of rows which should be visible at any one time. The widget will request a size which will allow <b>XmNvisibleRows</b> rows to be displayed.</dd> 
<dt><b>XmNwrapType</b></dt> 
<dd>When <b>XmNmultiLineCell</b> is true this resource specifies how to break the lines. When set to XbaeWrapNone, lines are broken on newlines only. When set to XbaeWrapContinuous, long lines are further broken up so they fit in their cell. When set to XbaeWrapWord the breaking of long lines occures preferably on spaces.</dd> 
<dt><b>XmNwriteCellCallback</b></dt> 
<dd>Specifies a list of callbacks to be called when a cell value changes and an <b>XmNdrawCellCallback</b> is defined. A pointer to an <b>XbaeMatrixWriteCellCallbackStruct</b> is passed to the callbacks. The <b>XmNwriteCellCallback</b> allows data to be written back into the application's data structure and must be defined for an editable <b>XbaeMatrix</b> with an <b>XmNdrawCellCallback</b>.</dd> 
<dt><b>XmNxmRowLabels</b></dt> 
<dd>Points to an array of XmStrings to be drawn to the left of each row. If <b>XmNxmRowLabels</b> is <small>NULL,</small> <b>XmNrowLabels</b> will be used. This resource is copied.</dd> 
<dt><b>XmNxmColumnLabels</b></dt> 
<dd>Points to an array of XmStrings to be drawn above each column. If <b>XmNxmColumnLabels</b> is <small>NULL,</small> <b>XmNcolumnLabels</b> will be used. This resource is copied.</dd>
</dl> <h2>Inherited Resources</h2>
<p>The following table lists the resources which <b>XbaeMatrix</b> inherits from it's superclasses <b>XmManager</b>, <b>Compositeand</b> <b>Core</b>. For a complete description of each resource, refer to the man page for that superclass. The codes in the ``Access'' column indicate whether the given resource can be set at creation time (C), or set by using XtSetValues (S), or retrieved by using XtGetValues (G).</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td colspan="5" style="text-align: center;">XmManager Resource Set</td> </tr> <tr style="border-bottom-style: double;"> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNbottomShadowColor</td> <td style="border-right-style: solid;">XmCBottomShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNbottomShadowPixmap</td> <td style="border-right-style: solid;">XmCBottomShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNforeground</td> <td style="border-right-style: solid;">XmCForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNhighlightColor</td> <td style="border-right-style: solid;">XmCHighlightColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNhighlightPixmap</td> <td style="border-right-style: solid;">XmCHighlightPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNinitialFocus</td> <td style="border-right-style: solid;">XmCInitialFocus</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNnavigationType</td> <td style="border-right-style: solid;">XmCNavigationType</td> <td style="border-right-style: solid;">XmNavigationType</td> <td style="border-right-style: solid;">XmTAB_GROUP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNshadowThickness</td> <td style="border-right-style: solid;">XmCShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNstringDirection</td> <td style="border-right-style: solid;">XmCStringDirection</td> <td style="border-right-style: solid;">XmStringDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtopShadowColor</td> <td style="border-right-style: solid;">XmCTopShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtopShadowPixmap</td> <td style="border-right-style: solid;">XmCTopShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtraversalOn</td> <td style="border-right-style: solid;">XmCTraversalOn</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNunitType</td> <td style="border-right-style: solid;">XmCUnitType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr>
</table>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td colspan="5" style="text-align: center;">Composite Resource Set</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNchildren</td> <td style="border-right-style: solid;">XmCReadOnly</td> <td style="border-right-style: solid;">WidgetList</td> <td style="border-right-style: solid;">NULL</td> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNinsertPosition</td> <td style="border-right-style: solid;">XmCInsertPosition</td> <td style="border-right-style: solid;">XtOrderProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;">XmNnumChildren</td> <td style="border-right-style: solid;">XmCReadOnly</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">0</td> <td>G</td> </tr>
</table>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td colspan="5" style="text-align: center;">Core Resource Set</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNaccelerators</td> <td style="border-right-style: solid;">XmCAccelerators</td> <td style="border-right-style: solid;">XtAccelerators</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNancestorSensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNbackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNbackgroundPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNborderColor</td> <td style="border-right-style: solid;">XmCBorderColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">XtDefaultForeground</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNborderPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNborderWidth</td> <td style="border-right-style: solid;">XmCBorderWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">1</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNcolormap</td> <td style="border-right-style: solid;">XmCColormap</td> <td style="border-right-style: solid;">Colormap</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNdepth</td> <td style="border-right-style: solid;">XmCDepth</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNheight</td> <td style="border-right-style: solid;">XmCHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNinitialResourcesPersistent</td> <td style="border-right-style: solid;">XmCInitialResourcesPersistent</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>C</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNmappedWhenManaged</td> <td style="border-right-style: solid;">XmCMappedWhenManaged</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNscreen</td> <td style="border-right-style: solid;">XmCScreen</td> <td style="border-right-style: solid;">Screen</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNsensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNtranslations</td> <td style="border-right-style: solid;">XmCTranslations</td> <td style="border-right-style: solid;">XtTranslations</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNwidth</td> <td style="border-right-style: solid;">XmCWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XmNx</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;">XmNy</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr>
</table> <h2>Callback Information</h2>
<dl> 
<dt><b>XbaeMatrixAnyCallbackStruct</b></dt> 
<dd>A callback struct that is suitable for all callbacks that require the <i>reason</i>, <i>event</i>, <i>row</i> and <i>column</i> to be available. Any callback called may therefore cast the third parameter to the following struct in <b>XbaeMatrix</b> and can rest assured that evrything in it will be available.  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixAnyCallbackStruct;</b></td> </tr> </table> </dd>
</dl> <p>Each of the members are set to the appropriate struct for the callback.</p>
<p>If this idea is a little foreign to you, recommended reading is K&amp;R II page 213.</p> <dl> 
<dt><b>XmNdefaultActionCallback</b></dt> 
<dd>Callbacks on the <b>XmNdefaultActionCallback</b> list are called when the DefaultAction() action occurs. The application can bind the DefaultAction() action to any pointer based event. When a double click occurs on this pointer event, DefaultAction() will call the callbacks on the <b>XmNdefaultActionCallback</b> list. A pointer to the following structure is passed to each callback on the <b>XmNdefaultActionCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixDefaultActionCallbackStruct;</b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeDefaultActionReason .</b></dd> 
<dt><i>event</i></dt> 
<dd>The event that invoked this callback.</dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell in which the double click occurred.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell in which the double click occurred.</dd> 
<dt><i>event</i></dt> 

</dl>
<p>If an application has an <b>XmNdefaultActionCallback</b>, then the callbacks on the list will be called when the user clicks twice in a cell within <b>XmNdoubleClickInterval</b>, enabling some action to occur for the particular cell.</p> <dl> 
<dt><b>XmNdrawCellCallback</b></dt> 
<dd>Callbacks on the <b>XmNdrawCellCallback</b> list are called when the widget needs to draw a cell. A pointer to the following structure is passed to each callback on the <b>XmNdrawCellCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>width;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>height;</i></td> </tr> <tr> <td></td> <td><b>XbaeCellType</b></td> <td><i>type;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>string;</i></td> </tr> <tr> <td></td> <td><b>Pixmap</b></td> <td><i>pixmap;</i></td> </tr> <tr> <td></td> <td><b>Pixmap</b></td> <td><i>mask;</i></td> </tr> <tr> <td></td> <td><b>Pixel</b></td> <td><i>foreground;</i></td> </tr> <tr> <td></td> <td><b>Pixel</b></td> <td><i>background;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>depth;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixDrawCellCallbackStruct;</b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeDrawCellReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>Always set to <small>NULL</small></dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell that needs to be drawn.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell that needs to be drawn.</dd> 
<dt><i>width</i></dt> 
<dd>The width of the cell that needs to be drawn.</dd> 
<dt><i>height</i></dt> 
<dd>The height of the cell that needs to be drawn.</dd> 
<dt><i>type</i></dt> 
<dd>The type of ``data'' the programmer wants drawn in the cell, or which field should be looked at for data to draw: string or pixmap.</dd> 
<dt><i>string</i></dt> 
<dd>The string to draw if <i>type</i> is set to <b>XbaeString</b> or <b>XbaeStringFree</b>.</dd> 
<dt><i>pixmap</i></dt> 
<dd>The pixmap to copy if <i>type</i> is set to <b>XbaePixmap</b>. It will be clipped to width by height if necessary.</dd> 
<dt><i>mask</i></dt> 
<dd>A mask for the pixmap as obtained from the XPM library. <i>mask</i> is only necessary when <i>pixmap</i> has a depth greater than one.</dd> 
<dt><i>foreground</i></dt> 
<dd>The foreground color of the cell.</dd> 
<dt><i>background</i></dt> 
<dd>The background color of the cell.</dd> 
<dt><i>depth</i></dt> 
<dd>The depth of the pixmap image (in bits per pixel).</dd>
</dl>
<p>If the application adds this callback, when the <b>XbaeMatrix</b> determines that a cell at (row, column) needs to be redrawn, the normal cell drawing mechanism will be skipped and this callback called so the application can tell the widget what to put in the cell.</p>
<p>The <i>type</i> field is defaulted to <b>XbaeString</b> and no cacheing or saving of the string or pixmap is done.</p>
<p>If the application sets <i>type</i> to XbaePixmap, the width, height and depth of the returned pixmap will be calculated with a call to <b>XGetGeometry()</b>. If the programmer wishes to supply the width, height and depth there is a marked improvement as a round trip to the X server is avoided. Note that all geometry parameters must be supplied to ensure successful display of the pixmap.</p>
<p>If a <i>mask</i> is also provided, it will be used to display the pixmap transparently. Pixmaps drawn in cells also respect the value of <b>XmNcolumnAlignments</b>.</p>
<p>By defining an <b>XmNdrawCellCallback</b> the need for the storage of the <b>XbaeMatrix</b> data within the matrix is eliminated and can prove to be advantageous for memory usage.</p>
<p>To write the data back to the application, use the <b>XmNwriteCellCallback</b> described below.</p> <dl> 
<dt><b>XmNenterCellCallback</b></dt> 
<dd>Callbacks on the <b>XmNenterCellCallback</b> list are called from the EditCell() action just before a cell is edited to determine it's editability. A pointer to the following structure is passed to each callback on the <b>XmNenterCellCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>position;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>pattern;</i></td> </tr> <tr> <td></td> <td><b>Boolean</b></td> <td><i>auto_fill;</i></td> </tr> <tr> <td></td> <td><b>Boolean</b></td> <td><i>convert_case;</i></td> </tr> <tr> <td></td> <td><b>Boolean</b></td> <td><i>overwrite_mode;</i></td> </tr> <tr> <td></td> <td><b>Boolean</b></td> <td><i>select_text;</i></td> </tr> <tr> <td></td> <td><b>Boolean</b></td> <td><i>map;</i></td> </tr> <tr> <td></td> <td><b>Cardinal</b></td> <td><i>num_params;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>*params;</i></td> </tr> <tr> <td></td> <td><b>Boolean</b></td> <td><i>doit;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixEnterCellCallbackStruct;</b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeEnterCellReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>The event that invoked the callback.</dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell about to be edited.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell about to be edited.</dd> 
<dt><i>position</i></dt> 
<dd>The location of the cursor in the text field. The default is to place the cursor at the end of the string in the cell.</dd> 
<dt><i>pattern</i></dt> 
<dd>A pattern for the <b>XbaeInput</b> widget (see <a href="/docs/linux/man/3-xbaeinput/">XbaeInput</a>(3)). The default is to not specify a <i>pattern</i>.</dd> 
<dt><i>auto_fill</i></dt> 
<dd>Used in conjunction with the setting of the <i>pattern</i> to allow literals in the <i>pattern</i> to be automatically inserted.</dd> 
<dt><i>convert_case</i></dt> 
<dd>If the <i>pattern</i> specifies an upper or lower case letter, the character typed in the position can automatically be converted to the appropriate case when set to True. The default is to not convert the case of the typed letter.</dd> 
<dt><i>overwrite_mode</i></dt> 
<dd>Normally, the cursor appears as the familiar I caret. By setting <i>overwrite_mode</i> to True, the text field will go into overwrite mode where keystrokes replace the character underneath the block cursor.</dd> 
<dt><i>select_text</i></dt> 
<dd>Indicates whether the text in the cell should be highlighted (only valid if <i>doit</i> is set to True also.</dd> 
<dt><i>map</i></dt> 
<dd>Tells the matrix if the <b>XmText</b> should be mapped onto the cell. Only makes sense if <i>doit</i> is set to False.</dd> 
<dt><i>num_params</i></dt> 
<dd>The number of String parameters passed to the EditCell() action.</dd> 
<dt><i>params</i></dt> 
<dd>An array containing the num_params String parameters passed to the EditCell() action.</dd> 
<dt><i>doit</i></dt> 
<dd>Indicates whether or not this cell is editable. Setting doit to False will make this cell not editable. The default value is True.</dd>
</dl>
<p>If the application determines that the cell at (<i>row</i>, <i>column</i>) is not editable, it should set the doit flag to False. If the <i>map</i> flag is also set to False, <b>XbaeMatrix</b> will not place the <b>XmText</b> cell editor on the cell. If <i>map</i> is left as True, the <b>XmText</b> will be placed on the cell but the user will not be able to add or delete characters from it. If the application leaves <i>doit</i> as True, then the TextField will be editable. In addition, if <i>select_text</i> is set to True, the text in the cell will be selected via <b>XmTextSetSelection</b>. Assuming <b>XmNpendingDelete</b> for the <b>XmText</b> is also True, the selected text will be deleted as soon as the next text insertion occurs.</p> <dl> 
<dt><b>XmNlabelActivateCallback</b></dt> 
<dd>Callbacks on the <b>XmNlabelActivateCallback</b> list are called after a button label has been activated via a mouse click. A pointer to the following structure is passed to each callback on the <b>XmNlabelActivateCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>Boolean</b></td> <td><i>row_label;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>label;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixLabelActivateCallbackStruct;</b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeLabelActivateReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>The event that invoked this callback.</dd> 
<dt><i>row</i></dt> 
<dd>The row number of the button label or -1 if the button was a column label.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the button label or -1 if the button was a row label.</dd> 
<dt><i>row_label</i></dt> 
<dd>If the button label that invoked the callback is a row label, then this value is set to True. If it was a column label then it is set to False.</dd> 
<dt><i>label</i></dt> 
<dd>The label on the button that was pressed.</dd>
</dl>
<p>When the <b>XbaeMatrix</b> receives a ButtonRelease event on the same button label that it received a ButtonPress event, the <b>XmNlabelActivateCallback</b> is called to allow the programmer to respond to the event. The callback has been provided to emulate some popular spreadsheets on the market.</p> <dl> 
<dt><b>XmNleaveCellCallback</b></dt> 
<dd>Callbacks on the <b>XmNleaveCellCallback</b> list are called from the EditCell() and CommitEdit() actions just before the edit to the current cell is committed. The application can validate the changes made to the cell, and allow or disallow them. A pointer to the following structure is passed to each callback on the <b>XmNleaveCellCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row, column;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>value;</i></td> </tr> <tr> <td></td> <td><b>Boolean</b></td> <td><i>doit;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixLeaveCellCallbackStruct;</b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeLeaveCellReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>The event that invoked this callback.</dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell being edited.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell being edited.</dd> 
<dt><i>value</i></dt> 
<dd>Contains the new data which will be stored in this cell if doit is True. The memory pointed to by value may be modified, or if the new contents are larger than the current contents, then value should be set to point to a larger piece of allocated memory.</dd> 
<dt><i>doit</i></dt> 
<dd>Indicates whether the edits applied to this cell should actually be stored into <b>XbaeMatrix</b>. Setting doit to False will cause the changes to be discarded and the cell will retain its original value. The default value is True.</dd>
</dl>
<p>If the application determines that the value entered in the cell at (row, column) is not valid, it should set the doit flag to False. This will prevent the changes from being stored in the cell. The TextField edit widget will remain on the current cell. If the application leaves doit as True, then the changes made to the cell will be committed and the TextField will move to the next cell or be unmapped. The application can also modify the String in value, e.g. to force a String to be all upper case.</p> <dl> 
<dt><b>XmNmodifyVerifyCallback</b></dt> 
<dd>Callbacks on the <b>XmNmodifyVerifyCallback</b> list are called while a cell is being edited. The callbacks are called before text is inserted into or deleted from the TextField edit widget. A pointer to the following structure is passed to each callback on the <b>XmNmodifyVerifyCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>XmTextVerifyCallbackStruct</b></td> <td><i>*verify;</i></td> </tr> <tr> <td></td> <td><b>const char</b></td> <td><i>*prev_text;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixModifyVerifyCallbackStruct;</b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeModifyVerifyReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>Always set to NULL.</dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell being edited.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell being edited.</dd> 
<dt><i>verify</i></dt> 
<dd>The contents of this structure and its use are documented in the <b>XmText(3X)</b> man page.</dd> 
<dt><i>prev_text</i></dt> 
<dd>The contents of the cell as seen by this user before the new text. If other text has already been entered, this value will not match the official <b>XbaeMatrix</b> value of the cell. This pointer and the string should not be modified.</dd>
</dl> <dl> 
<dt><b>XmNprocessDragCallback</b></dt> 
<dd>Callbacks on the <b>XmNprocessDragCallback</b> list are called from the ProcessDrag() action. The application can bind the ProcessDrag() action to any pointer based event, though by default it is bound to the Button2Down event. When this event occurs, ProcessDrag() will call the callbacks on the <b>XmNprocessDragCallback</b> list. A pointer to the following structure is passed to each callback on the <b>XmNprocessDragCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>string;</i></td> </tr> <tr> <td></td> <td><b>XbaeCellType</b></td> <td><i>type;</i></td> </tr> <tr> <td></td> <td><b>Pixmap</b></td> <td><i>pixmap;</i></td> </tr> <tr> <td></td> <td><b>Pixmap</b></td> <td><i>mask;</i></td> </tr> <tr> <td></td> <td><b>Cardinal</b></td> <td><i>num_params;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>*params;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixProcessDragCallbackStruct; </b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeProcessDragReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>The XEvent which invoked the ProcessDrag() action.</dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell where the drag was initiated..</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell where the drag was initiated..</dd> 
<dt><i>string</i></dt> 
<dd>The string in the cell where the drag was initiated if <i>type</i> is <b>XbaeString</b> or <b>XbaeStringFree</b>. This is provided as a convenience to the application.</dd> 
<dt><i>type</i></dt> 
<dd>The type of the cell in which the drag was initiated.</dd> 
<dt><i>pixmap</i></dt> 
<dd>The pixmap in the cell where the drag was initiated if <i>type</i> is <b>XbaePixmap</b>. This is provided as a convenience to the application.</dd> 
<dt><i>mask</i></dt> 
<dd>A mask for the pixmap as obtained from the XPM library. <i>mask</i> is only necessary when <i>pixmap</i> has a depth greater than one. Also provided as a convenience to the application.</dd> 
<dt><i>num_params</i></dt> 
<dd>The number of String parameters passed to the ProcessDrag() action.</dd> 
<dt><i>params</i></dt> 
<dd>An array containing the num_params String parameters passed to the ProcessDrag() action.</dd>
</dl>
<p>The application can use the <b>XmNprocessDragCallback</b> list to implement particular processing for Motif's drag-and-drop.</p> <dl> 
<dt><b>XmNresizeCallback</b></dt> 
<dd>Callbacks on the <b>XmNresizeCallback</b> list are called when the <b>XbaeMatrix</b> widget is resized. A pointer to the following structure is passed to <br/> each callback on the <b>XmNresizeCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>Dimension</b></td> <td><i>width;</i></td> </tr> <tr> <td></td> <td><b>Dimension</b></td> <td><i>height;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixResizeCallbackStruct; </b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeResizeReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>Always set to <small>NULL</small></dd> 
<dt><i>row</i></dt> 
<dd>Set to the number of rows in the matrix (provided for convenience).</dd> 
<dt><i>column</i></dt> 
<dd>Set to the number of columns in the matrix (provided for convenience).</dd> 
<dt><i>width</i></dt> 
<dd>The new width of the <b>XbaeMatrix</b> widget.</dd> 
<dt><i>height</i></dt> 
<dd>The new height of the <b>XbaeMatrix</b> widget.</dd>
</dl>
<p>The application can use the <b>XmNresizeCallback</b> to adjust such resources as <b>XmNcolumnWidths</b>, <b>XmNvisibleColumns</b> and <b>XmNvisibleRows</b> when the widget containing an <b>XbaeMatrix</b> widget is resized.</p> <dl> 
<dt><b>XmNresizeColumnCallback</b></dt> 
<dd>Callbacks on the <b>XmNresizeColumnCallback</b> list are called when a column of the <b>XbaeMatrix</b> widget is dynamically resized by the user. A pointer to the following structure is passed to each callback on the <b>XmNresizeColumnCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent </b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>which;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>columns;</i></td> </tr> <tr> <td></td> <td><b>short</b></td> <td><i>*column_widths;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixResizeColumnCallbackStruct; </b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeResizeColumnReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>The XEvent that ended the resize. The event will be of type <b>XButtonReleasedEvent</b>.</dd> 
<dt><i>row</i></dt> 
<dd>The row in which the <b>ResizeColumn()</b> action began.</dd> 
<dt><i>column</i></dt> 
<dd>The column in which the <b>ResizeColumn()</b> action began (and ended).</dd> 
<dt><i>which</i></dt> 
<dd>The column that was resized in the <b>ResizeColumn()</b> action.</dd> 
<dt><i>columns</i></dt> 
<dd>The number of columns in the <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column_widths</i></dt> 
<dd>The widths of each column as they stand <i>after</i> the <b>ResizeColumn()</b> action.</dd>
</dl>
<p>The application can use the <b>XmNresizeColumnCallback</b> to perform post processing after a column has been resized. By adjusting the values contained in <i>column_widths</i> the <b>XbaeMatrix</b> widget will use the values upon return from the callback. Changing the number of columns in the matrix in the <b>XmNresizeColumnCallback</b> should be used carefully as it may cause unexpected results.</p> 

<dl> 
<dt><b>XmNselectCellCallback</b></dt> 
<dd>Callbacks on the <b>XmNselectCellCallback</b> list are called from the SelectCell() action. The application can bind the SelectCell() action to any pointer based event. When this event occurs, SelectCell() will call the callbacks on the <b>XmNselectCellCallback</b> list. A pointer to the following structure is passed to each callback on the <b>XmNselectCellCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>Boolean</b></td> <td><i>**selected_cells;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>**cells;</i></td> </tr> <tr> <td></td> <td><b>Cardinal</b></td> <td><i>num_params;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>*params;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixSelectCellCallbackStruct; </b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeSelectCellReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>The XEvent which invoked the SelectCell() action.</dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell which was selected.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell which was selected.</dd> 
<dt><i>selected_cells</i></dt> 
<dd>The value of the <b>XmNselectedCells</b> resource. This is provided as a convenience to the application and will be <small>NULL</small> if no cells have yet been selected.</dd> 
<dt><i>cells</i></dt> 
<dd>The value of the <b>XmNcells</b> resource. This is provided as a convenience to the application and will be <small>NULL</small> if no cells have been specified or the <b>XmNdrawCellCallback</b> is being used.</dd> 
<dt><i>num_params</i></dt> 
<dd>The number of String parameters passed to the SelectCell() action.</dd> 
<dt><i>params</i></dt> 
<dd>An array containing the num_params String parameters passed to the SelectCell() action.</dd>
</dl>
<p>The application can use the <b>XmNselectCellCallback</b> list to implement it's own selection model. The <b>XbaeMatrixSelectCellCallbackStruct</b> contains the array of String parameters passed to the SelectCell() action which invoked this callback. By binding the SelectCell() action to various events via the translation manager, and using String action parameters to distinguish them, the application can implement various selection models. For example, the following translations could be used to implement a model in which a modifier key indicates whether a single cell or an entire row should be selected. The callbacks on the <b>XmNselectCellCallback</b> list would examine the parameter and take the appropriate action.</p>

<table> <tr> <td>#override\n\ </td> </tr> <tr> <td></td> <td>Shift&lt;Btn1Down&gt;:</td> <td>SelectCell(cell)\n\ </td> </tr> <tr> <td></td> <td>Ctrl&lt;Btn1Down&gt;:</td> <td>SelectCell(row)</td> </tr>
</table>
<p>The callbacks on the <b>XmNselectCellCallback</b> list can also be used in other ways, e.g. to pop up a cell specific menu.</p>
<p><b>NOTE:</b> If no cells have been selected, the value of <i>selected_cells</i> will be <small>NULL.</small> The same applies for <i>cells</i>. Care must be taken so as not to dereference these members of the callback struct.</p> <dl> 
<dt><b>XmNtrackCellCallback</b></dt> 
<dd>Callbacks on the <b>XmNtrackCellCallback</b> list are being called by the HandleTracking() action, which is triggered by pointer motion. One of the purposes of this callback list is to figure out from which cell to which cell the pointer is being moved. A pointer to the <b>XbaeMatrixTrackCellCallbackStruct</b> structure is being passed. Its fields are defined as :  <table> <tr> <td colspan="3"><b>typedef struct _XbaeMatrixTrackCellCallbackStruct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row, column;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>prev_row, prev_column;</i></td> </tr> <tr> <td></td> <td><b>Position</b></td> <td><i>pointer_x, pointer_y;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixTrackCellCallbackStruct;</b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeSelectCellReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>The XEvent which invoked the HandleTracking() action.</dd> 
<dt><i>row</i></dt> 
<dd>This is the row number that the pointer is currently in.</dd> 
<dt><i>column</i></dt> 
<dd>This is the column number that the pointer is currently in.</dd> 
<dt><i>prev_row</i></dt> 
<dd>The row that the pointer was previously in.</dd> 
<dt><i>prev_column</i></dt> 
<dd>The column that the pointer was previously in.</dd> 
<dt><i>pointer_x</i></dt> 
<dd>The x position of the pointer.</dd> 
<dt><i>pointer_y</i></dt> 
<dd>The y position of the pointer.</dd>
</dl> 
<dl> 
<dt><b>XmNtraverseCellCallback</b></dt> 
<dd>Callbacks on the <b>XmNtraverseCellCallback</b> list are called from the EditCell() action and when <b>XbaeMatrix</b> receives or looses focus. The application can customize cell traversal using these callbacks. <b>XbaeMatrix</b> has a default traversal order, outlined below, which the application can override. A pointer to the following structure is passed to each callback on the <b>XmNtraverseCellCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>next_row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>next_column;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>fixed_rows;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>fixed_columns;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>trailing_fixed_rows;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>trailing_fixed_columns;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>num_rows;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>num_columns;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>param;</i></td> </tr> <tr> <td></td> <td><b>XrmQuark</b></td> <td><i>qparam;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixTraverseCellCallbackStruct;</b></td> </tr> </table> </dd>
</dl> <dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeTraverseCellReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>The event that invoked this callback.</dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell currently being edited.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell currently being edited.</dd> 
<dt><i>next_row</i></dt> 
<dd>The row number of the next cell to be edited, this can be changed by the application.</dd> 
<dt><i>next_column</i></dt> 
<dd>The column number of the next cell to be edited, this can be changed by the application.</dd> 
<dt><i>fixed_rows</i></dt> 
<dd>The value of the <b>XmNfixedRows</b> resource. This is provided as a convenience for the application in calculating the next_row and next_column fields.</dd> 
<dt><i>fixed_columns</i></dt> 
<dd>The value of the <b>XmNfixedColumns</b> resource. This is provided as a convenience for the application in calculating the next_row and next_column fields.</dd> 
<dt><i>trailing_fixed_rows</i></dt> 
<dd>The value of the <b>XmNtrailingFixedRows</b> resource. This is provided as a convenience for the application in calculating the next_row and next_column fields.</dd> 
<dt><i>trailing_fixed_columns</i></dt> 
<dd>The value of the <b>XmNtrailingFixedColumns</b> resource. This is provided as a convenience for the application in calculating the next_row and next_column fields.</dd> 
<dt><i>num_rows</i></dt> 
<dd>The value of the <b>XmNrows</b> resource. This is provided as a convenience for the application in calculating the next_row and next_column fields.</dd> 
<dt><i>num_columns</i></dt> 
<dd>The value of the <b>XmNcolumns</b> resource. This is provided as a convenience for the application in calculating the next_row and next_column fields.</dd> 
<dt><i>param</i></dt> 
<dd>The String value of the parameter passed to the EditCell() action.</dd> 
<dt><i>qparam</i></dt> 
<dd>The XrmQuark value of the parameter passed to the EditCell() action.</dd>
</dl>
<p>The EditCell() action takes an arbitrary parameter which it passes through to the callbacks on the <b>XmNtraverseCellCallback</b> list in both String and XrmQuark forms. The EditCell() action recognizes five special parameters which it uses to implement it's default cell traversal. These parameters and their corresponding traversal results are:</p>
<dl> 
<dt><i>Pointer</i></dt> 
<dd>Set next_row and next_column to the cell underneath the mouse pointer.</dd> 
<dt><i>Left</i></dt> 
<dd>If we are currently editing cell (XmNfixedRows, XmNfixedColumns), then do not move. Otherwise move one column to the left, if that column is less than <b>XmNfixedColumns</b> , then move up to the last column of the row above.</dd> 
<dt><i>Right</i></dt> 
<dd>If we are currently editing cell (XmNrows - 1, XmNcolumns - 1), then do not move. Otherwise move one column to the right, if that column is greater than or equal to <b>XmNcolumns</b> , then move down to column <b>XmNfixedColumns</b> of the row below.</dd> 
<dt><i>Up</i></dt> 
<dd>Move up one row. If that row is less than <b>XmNfixedRows</b> , then move to the last row.</dd> 
<dt><i>Down</i></dt> 
<dd>Move down one row. If that row is greater than or equal to <b>XmNrows</b> , then move to row <b>XmNfixedRows</b>.</dd>
</dl>
<p>If the EditCell() action recognizes one of these special parameters, it calculates the new cell to be edited accordingly and stores the results in the next_row and next_column fields of the <b>XbaeMatrixTraverseCellCallbackStruct</b>. If EditCell() does not recognize it's parameter, it sets next_row and next_column to the current row and column. It also stores a String and XrmQuark version of it's parameter in the param and qparam fields. EditCell() then calls the callbacks on the <b>XmNtraverseCellCallback</b> list. These callbacks can examine the parameter and recalculate the next_row and next_column fields appropriately. The application can override the default calculation for the special parameters, or it can define an entirely new parameter with a corresponding new calculation. It would do this by binding EditCell() with a new application specific parameter to an event in a translation table. It is expected that application callbacks will use the XrmQuark version of the parameter for efficiency reasons (by statically creating the new XrmQuarks and comparing them against the incoming qparam).</p>
<p>When <b>XbaeMatrix</b> receives the focus it will also call the <b>XmNtraverseCellCallback</b> callbacks before returning to the current cell or the upper left most visible cell if no cell is currently edited. The <b>XbaeMatrixTraverseCellCallbackStruct</b> will have param and qparm set to <i>Focus.</i> If there is no current cell row and column will be set to -1.</p>
<p>When XbaeMatrix looses the focus it will also call the <b>XmNtraverseCellCallback</b> with param and qparm set to <i>LoosingFocus.</i></p> <dl> 
<dt><b>XmNvalueChangedCallback</b></dt> 
<dd>Callbacks on the <b>XmNvalueChangedCallback</b> list are called while a cell is being edited. The callbacks are called after text is inserted into or deleted from the TextField edit widget. A pointer to the following structure is passed to each callback on the <b>XmNvalueChangedCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td> XbaeReasonType reason;</td> </tr> <tr> <td> XEvent *event;</td> </tr> <tr> <td> int row;</td> </tr> <tr> <td> int column;</td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixValueChangedCallbackStruct;</b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeValueChangedReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>The event that triggered this callback.</dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell being edited.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell being edited.</dd>
</dl> <dl> 
<dt><b>XmNwriteCellCallback</b></dt> 
<dd>Callbacks (although it probably only makes sense to have one) on the <b>XmNwriteCellCallback</b> list are called when the widget needs to write data to a cell, but only when <b>XmNdrawCellCallback</b> is defined. A pointer to the following structure is passed to each callback on the <b>XmNwriteCellCallback</b> list:  <table> <tr> <td colspan="3"><b>typedef struct</b></td> </tr> <tr> <td>{</td> </tr> <tr> <td></td> <td><b>XbaeReasonType</b></td> <td><i>reason;</i></td> </tr> <tr> <td></td> <td><b>XEvent</b></td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>row;</i></td> </tr> <tr> <td></td> <td><b>int</b></td> <td><i>column;</i></td> </tr> <tr> <td></td> <td><b>XbaeCellType</b></td> <td><i>type;</i></td> </tr> <tr> <td></td> <td><b>String</b></td> <td><i>string;</i></td> </tr> <tr> <td></td> <td><b>Pixmap</b></td> <td><i>pixmap;</i></td> </tr> <tr> <td></td> <td><b>Pixmap</b></td> <td><i>mask;</i></td> </tr> <tr> <td colspan="3"><b>} XbaeMatrixWriteCellCallbackStruct;</b></td> </tr> </table> </dd>
</dl> 
<dl> 
<dt><i>reason</i></dt> 
<dd>Set to <b>XbaeWriteCellReason</b>.</dd> 
<dt><i>event</i></dt> 
<dd>Always set to <small>NULL</small></dd> 
<dt><i>row</i></dt> 
<dd>The row number of the cell that needs to be written.</dd> 
<dt><i>column</i></dt> 
<dd>The column number of the cell that needs to be written.</dd> 
<dt><i>type</i></dt> 
<dd>The type of ``data'' contained in the cell, either <b>XbaeString</b> or <b>XbaePixmap</b>.</dd> 
<dt><i>string</i></dt> 
<dd>The string to store if <i>type</i> is set to <b>XbaeString</b>.</dd> 
<dt><i>pixmap</i></dt> 
<dd>The pixmap to store if <i>type</i> is set to <b>XbaePixmap</b>. (maybe a little meaningless unless you can edit a pixmap in a cell)</dd> 
<dt><i>mask</i></dt> 
<dd>A mask for the pixmap as obtained from the XPM library. <i>mask</i> is only necessary when <i>pixmap</i> has a depth greater than one.</dd>
</dl>
<p>If the application adds this callback, when the <b>XbaeMatrix</b> is editable and has been assigned an <b>XmNdrawCellCallback</b>, data on the widget can be edited and stored back in the application's data structure. Only if an <b>XmNdrawCellCallback</b> has been assigned to the <b>XbaeMatrix</b> widget, will the <b>XmNwriteCellCallback</b> be called.</p>
<p>At the moment, <i>pixmap</i> and <i>mask</i> will be sent to the <b>XmNwriteCellCallback</b> as <small>NULL.</small></p> <h2>Translations</h2>
<p><b>XbaeMatrix</b> inherits translations from <b>XmManager</b>. In addition, <b>XbaeMatrix</b> uses the following translation: </p>
<table> <tr> <td>:&lt;Btn1Up&gt;:</td> <td>DefaultAction()\n\ </td> </tr> <tr> <td>:&lt;Btn1Down&gt;:</td> <td>DefaultAction() EditCell(Pointer)\n\ </td> </tr> <tr> <td>:Shift&lt;Btn2Down&gt;:</td> <td>ResizeColumns()\n\ </td> </tr> <tr> <td>:&lt;Btn2Down&gt;:</td> <td>ProcessDrag()\n\ </td> </tr> <tr> <td>:&lt;Btn1Motion&gt;:</td> <td>HandleMotion() HandleTracking()()\n\ </td> </tr> <tr> <td>:&lt;Motion&gt;:</td> <td>HandleTracking()()\n\ </td> </tr> <tr> <td>:&lt;Btn4Down&gt;:</td> <td>ScrollRows(-50)()\n\</td> </tr> <tr> <td>:&lt;Btn5Down&gt;:</td> <td>ScrollRows( 50)()</td> </tr>
</table>

<p><b>XbaeMatrix</b> installs the following default <b>XmNtextTranslations</b> on the <b>TextField</b> edit widget: </p>
<table> <tr> <td>#override\n\ </td> </tr> <tr> <td>Shift ~Ctrl ~Meta ~Alt &lt;Key&gt;Tab:</td> <td>EditCell(Left)\n\ </td> </tr> <tr> <td>~Ctrl ~Meta ~Alt &lt;Key&gt;Tab:</td> <td>EditCell(Right)\n\ </td> </tr> <tr> <td>&lt;Key&gt;osfUp:</td> <td>EditCell(Up)\n\ </td> </tr> <tr> <td>&lt;Key&gt;osfDown:</td> <td>EditCell(Down)\n\ </td> </tr> <tr> <td>&lt;Key&gt;osfActivate:</td> <td>CommitEdit(False)\n\ </td> </tr> <tr> <td>~Shift ~Meta ~Alt &lt;Key&gt;Return:</td> <td>CommitEdit(False)\n\ </td> </tr> <tr> <td>&lt;Key&gt;osfCancel:</td> <td>CommitEdit(False)\n\ </td> </tr> <tr> <td>Shift Ctrl ~Meta ~Alt &lt;Key&gt;Tab:</td> <td>TraversePrev()\n\ </td> </tr> <tr> <td>Ctrl ~Meta ~Alt &lt;Key&gt;Tab:</td> <td>TraverseNext()\n\ </td> </tr> <tr> <td>&lt;Key&gt;osfPageDown:</td> <td>PageDown()\n\ </td> </tr> <tr> <td>&lt;Key&gt;osfPageUp:</td> <td>PageUp()\n</td> </tr>
</table> <h2>Action Routines</h2>
<dl> 
<dt>CancelEdit()</dt> 
<dd>If the single parameter to CancelEdit() is the String True, then it unmaps the edit TextField, discarding any changes which were made to the cell being edited. If the parameter is False, then CancelEdit() restores the edit TextField to the original contents of the cell, discarding any changes made to the cell being edited. The TextField is not unmapped.</dd> 
<dt>CommitEdit()</dt> 

</dl>
<p>CommitEdit() first calls any callbacks on the <b>XmNleaveCellCallback</b> list to determine if the changes made to the current cell are valid. If they are, it then saves any changes made to the cell into the cell. If the callbacks on the <b>XmNleaveCellCallback</b> list return that the changes are not valid, CommitEdit() does nothing.</p><p>If the changes are valid, CommitEdit() examines it's one parameter, which must be the string True or False. If the parameter is True, then the edit TextField is unmapped. If it is False, then the TextField is not unmapped.</p> <dl> 
<dt>DefaultAction()</dt> 

</dl>
<p>DefaultAction() sets up a mechanism for determining whether two successive mouse clicks form a double click. The DefaultAction() should normally be used in conjunction with other pointer based events and provides a mechanism for acting on double clicks in a cell.</p>
<dl> 
<dt>EditCell()</dt> 

</dl>
<p>EditCell() edits a new cell. EditCell() first calculates the new cell to edit based on it's single parameter. It then calls the callbacks on the <b>XmNtraverseCellCallback</b> list to allow them to specify a different cell to edit (see the discussion of <b>XmNtraverseCellCallback</b> above). EditCell() then calls the callbacks on the <b>XmNleaveCellCallback</b> list to determine if the changes made to the current cell are valid. If they are, it then saves any changes made to the cell into the cell. If the changes are not valid, EditCell() does nothing further.</p><p>If the changes are valid, EditCell() attempts to scroll the new cell to be edited so that it is fully visible. If the new cell is in a fixed row or column, EditCell() returns and does nothing further (these cells are not editable). Otherwise, EditCell() calls the callbacks on the <b>XmNenterCellCallback</b> list to determine if the new cell is editable. It then moves the <b>XmText</b> edit widget to the new cell, setting it's editability based on the return from the <b>XmNenterCellCallback</b> callbacks.</p> <dl> 
<dt>ProcessDrag()</dt> 

</dl>
<p>ProcessDrag() calls the callbacks on the <b>XmNprocessDragCallback</b> list, passing them a pointer to a <b>XbaeMatrixProcessDragCallbackStruct</b>.</p>
<dl> 
<dt>ResizeColumns()</dt> 

</dl>
<p>Allows the user to dynamically resize the column widths, provided that <b>XmNallowColumnResize</b> is True.</p>
<dl> 
<dt>ScrollRows()</dt> 
<dd>ScrollRows() makes the rows of the matrix scroll by the pixel amount specified by it's argument.</dd> 
<dt>ScrollColumns()</dt> 
<dd>ScrollColumns() makes the columns of the matrix scroll by the pixel amount specified by it's argument.</dd> 
<dt>SelectCell()</dt> 
<dd>SelectCell() calls the callbacks on the <b>XmNselectCellCallback</b> list, passing them a pointer to a <b>XbaeMatrixSelectCellCallbackStruct</b>. This structure will contain the String parameters passed to the SelectCell() action, among other things (see the discussion of <b>XmNselectCellCallback</b> above).</dd> 
<dt>TraverseNext()</dt> 
<dd>TraverseNext() will traverse out of the Matrix and into the next tab group.</dd> 
<dt>TraversePrev()</dt> 
<dd>TraversePrev() will traverse out of the Matrix and into the previous tab group.</dd> 
<dt>PageDown()</dt> 
<dd>PageDown() causes the Matrix to scroll down a full page. The text widget is placed on the first non fixed row of the new page.</dd> 
<dt>PageUp()</dt> 
<dd>PageUp() causes the Matrix to scroll up a full page. The text widget is placed on the first non fixed row of the new page.</dd>
</dl> <h2>Type Converters</h2>
<p>In addition to the standard type converters registered by Xt and Motif, <b>XbaeMatrix</b> registers the following additional type converters:</p>
<dl> 
<dt>CvtStringToStringArray()</dt> 
<dd>Converts a comma separated list of Strings to an array of String pointers, one for each substring. Commas in the list may be escaped with the character `\'. This converter allows the <b>XmNrowLabels</b> and <b>XmNcolumnLabels</b> resources to be specified in resource files.</dd> 
<dt>CvtStringToWidthArray()</dt> 
<dd>Converts a comma separated list of numeric Strings to an array of short integers. This converter allows the <b>XmNcolumnWidths</b> resource to be specified in resource files.</dd> 
<dt>CvtStringToMaxLengthArray()</dt> 
<dd>Converts a comma separated list of numeric Strings to an array of integers. This converter allows the <b>XmNcolumnMaxLengths</b> resource to be specified in resource files.</dd> 
<dt>CvtStringToAlignmentArray()</dt> 
<dd>Converts a comma separated list of alignments to an array of unsigned chars. This converter allows the <b>XmNcolumnLabelAlignments</b> and <b>XmNcolumnAlignments</b> resources to be specified in resource files.</dd> 
<dt>CvtStringToGridType()</dt> 
<dd>Converts a single string as discussed in <b>XmNgridType</b> to a grid type value. This converter allows <b>XmNgridType</b> to be specified in resource files.</dd> 
<dt>CvtStringToMatrixScrollBarDisplayPolicy()</dt> 
<dd>Converts a single string as discussed in <b>XmNhorizontalScrollBarDisplayPolicy</b> and <b>XmNverticalScrollBarDisplayPolicy</b> to a display policy value. This converter allows <b>XmNhorizontalScrollBarDisplayPolicy</b> and <b>XmNverticalScrollBarDisplayPolicy</b> to be specified in resource files.</dd> 
<dt>CvtStringToCellTable()</dt> 
<dd>Converts a comma separated list of Strings with \n delimited rows to a two dimensional array of String pointers. This converter allows the <b>XmNcells</b> resource to be specified in resource files.</dd> 
<dt>CvtStringToPixelTable()</dt> 
<dd>Converts a comma separated list of color names with \n delimited rows to a two dimensional array of Pixel values. This converter allows the <b>XmNcellBackgrounds</b>and<b>XmNcolors</b> resources to be specified in resource files.</dd> 
<dt>CvtStringToBooleanArray()</dt> 
<dd>Converts a comma separated list of string or numeric values to an array of Booleans. The converter recongnises a comma separated list of values. Each value is parsed such that if the first character is This converter allows the <b>XmNcolumnButtonLabels</b> and <b>XmNrowButtonLabels</b> resources to be specified in resource files.</dd>
</dl> <h2>Public Functions</h2>
<p>The following external entry points to <b>XbaeMatrix</b> class methods are defined:</p>
<p><b>XbaeCreateMatrix()</b></p>
 <table> <tr> <td colspan="3">Widget XbaeCreateMatrix()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>parent;</i></td> </tr> <tr> <td></td> <td>String</td> <td><i>name;</i></td> </tr> <tr> <td></td> <td>ArgList</td> <td><i>arglist;</i></td> </tr> <tr> <td></td> <td>Cardinal</td> <td><i>argcount;</i></td> </tr>
</table>

<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (arglist)</dd>
</dl>
<p><b>XbaeCreateMatrix()</b> creates an unmanaged instance of an XbaeMatrix widget and returns the associated widget ID.</p> <p><b>XbaeMatrixAddColumns()</b></p>
 <table> <tr> <td colspan="3">void XbaeMatrixAddColumns()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>position;</i></td> </tr> <tr> <td></td> <td>String</td> <td><i>*columns;</i></td> </tr> <tr> <td></td> <td>String</td> <td><i>*labels;</i></td> </tr> <tr> <td></td> <td>short</td> <td><i>*widths;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*max_lengths;</i></td> </tr> <tr> <td></td> <td>unsigned</td> <td><i>char *alignments;</i></td> </tr> <tr> <td></td> <td>unsigned</td> <td><i>char *label_alignments;</i></td> </tr> <tr> <td></td> <td>Pixel</td> <td><i>*colors;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>num_columns;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>position</i></dt> 
<dd>The column position before which to add the new columns. Must be greater than or equal to zero, and less than or equal to <b>XmNcolumns</b>.</dd> 
<dt><i>columns</i></dt> 
<dd>Points to an ordinary two dimensional array of String, or <small>NULL.</small> These Strings will be used to modify the <b>XmNcells</b> resource to populate the new columns. Each row in the array must have <b>XmNrows</b> elements and represents one of the new columns. columns must have <b>num_columns</b> rows. If columns is <small>NULL,</small> empty columns will be added.</dd> 
<dt><i>labels</i></dt> 
<dd>Points to an array of String, or <small>NULL.</small> These Strings will be used as the <b>XmNcolumnLabels</b> for the new columns. The labels array must have num_columns elements. If labels is <small>NULL,</small> and <b>XmNcolumnLabels</b> is set, then blank column labels will be used.</dd> 
<dt><i>widths</i></dt> 
<dd>Points to an array of short or <small>NULL.</small> These values will be used as the <b>XmNcolumnWidths</b> for the new columns. The widths array must have num_columns elements. if widths is NULL then a default width will be used for the new columns.</dd> 
<dt><i>max_lengths</i></dt> 
<dd>Points to an array of int, or <small>NULL.</small> These values will be used as the <b>XmNcolumnMaxLengths</b> for the new columns. The max_lengths array must have num_columns elements. If max_lengths is <small>NULL,</small> then the corresponding value from widths will be used.</dd> 
<dt><i>alignments</i></dt> 
<dd>Points to an array of unsigned char, or <small>NULL.</small> These values will be used as the <b>XmNcolumnAlignments</b> for the new columns. The alignments array must have num_columns elements. If alignments is <small>NULL,</small> then <b>XmALIGNMENT_BEGINNING</b> will be used.</dd> 
<dt><i>label_alignments</i></dt> 
<dd>Points to an array of unsigned char, or <small>NULL.</small> These values will be used as the <b>XmNcolumnLabelAlignments</b> for the new column labels. The label_alignments array must have num_columns elements. If label_alignments is <small>NULL,</small> then <b>XmALIGNMENT_BEGINNING</b> will be used.</dd> 
<dt><i>colors</i></dt> 
<dd>Points to an array of Pixel, or <small>NULL.</small> These values will be used to set the corresponding columns in the <b>XmNcolors</b> table for the new columns. The colors array must have num_columns elements. If colors is <small>NULL,</small> then <b>XmNforeground</b> will be used.</dd> 
<dt><i>num_columns</i></dt> 
<dd>The number of columns which are being added to the widget.</dd>
</dl>
<p><b>XbaeMatrixAddColumns()</b> allows the application developer to dynamically add new columns anywhere in the Matrix. The columns will be added before the column specified in position. Columns are numbered starting at zero. To append new columns onto the end of the Matrix, specify position as the total number of columns. Most of the arguments to <b>XbaeMatrixAddColumns()</b> may be specified as <small>NULL.</small> Default values will be used by the widget.</p>
<p>If the programmer attempts to add columns using <b>XbaeMatrixAddColumns()</b> when there are no rows, it will result in a warning message. There must be at least one row in the <b>XbaeMatrix</b> widget to add columns.</p>
<p>To maintain backward compatibility, the cell backgrounds cannot be set in a call to <b>XbaeMatrixAddColumns()</b> and must be set (if so desired) in a separate call to <b>XtVaSetValues()</b>.</p>
<p><b>XbaeMatrixAddRows()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixAddRows()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>position;</i></td> </tr> <tr> <td></td> <td>String</td> <td><i>*rows;</i></td> </tr> <tr> <td></td> <td>String</td> <td><i>*labels;</i></td> </tr> <tr> <td></td> <td>Pixel</td> <td><i>*colors;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>num_rows;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>position</i></dt> 
<dd>The row position before which to add the new rows. Must be greater than or equal to zero, and less than or equal to <b>XmNrows</b>.</dd> 
<dt><i>rows</i></dt> 
<dd>Points to an ordinary two dimensional array of String, or <small>NULL.</small> These Strings will be used to modify the <b>XmNcells</b> resource to populate the new rows. Each row in the array must have <b>XmNcolumns</b> elements and represents one of the new rows. rows must have num_rows rows. If rows is <small>NULL,</small> empty rows will be added.</dd> 
<dt><i>labels</i></dt> 
<dd>Points to an array of String, or <small>NULL.</small> These Strings will be used as the <b>XmNrowLabels</b> for the new rows. The labels array must have num_rows elements. If labels is <small>NULL,</small> and <b>XmNrowLabels</b> is set, then blank row labels will be used</dd> 
<dt><i>colors</i></dt> 
<dd>Points to an array of Pixel, or <small>NULL.</small> These values will be used to set the corresponding rows in the <b>XmNcolors</b> table for the new rows. The colors array must have num_rows elements. If colors is <small>NULL,</small> then <b>XmNforeground</b> will be used.</dd> 
<dt><i>num_rows</i></dt> 
<dd>The number of rows which are being added to the widget.</dd>
</dl>
<p><b>XbaeMatrixAddRows()</b> allows the application developer to dynamically add new rows anywhere in the Matrix. The rows will be added before the row specified in position. Rows are numbered starting at zero. To append new rows onto the end of the Matrix, specify position as the total number of rows.</p>
<p>To maintain backward compatibility, the cell backgrounds cannot be set in a call to <b>XbaeMatrixAddRows()</b> and must be set (if so desired) in a separate call to <b>XtVaSetValues()</b>.</p> <p><b>XbaeMatrixCancelEdit()</b></p>
 <table> <tr> <td colspan="3">void XbaeMatrixCancelEdit()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>Boolean</td> <td><i>unmap;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>unmap</i></dt> 
<dd>Specifies whether the TextField cell edit widget should be unmapped after the edit is canceled.</dd>
</dl>
<p><b>XbaeMatrixCancelEdit()</b> allows the application developer to programmatically cancel a cell edit in progress, discarding any changes made by the user. This function unmaps the TextField edit widget if the unmap flag is True. If unmap is False, the contents of the TextField are restored to their original value, and the TextField is not unmapped.</p>
<p><b>XbaeMatrixCommitEdit()</b></p> <table> <tr> <td colspan="3">Boolean XbaeMatrixCommitEdit()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>Boolean</td> <td><i>unmap;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An XbaeMatrix widget.</dd> 
<dt><i>unmap</i></dt> 
<dd>Specifies whether the TextField cell edit widget should be unmapped after an edit is successfully committed.</dd>
</dl>
<p><b>XbaeMatrixCommitEdit()</b> can be used by the application developer to programmatically commit an edit, saving any changes made by the user. This will cause the callbacks on the <b>XmNleaveCellCallback</b> list to be called to verify that the changes the user made are valid. If the changes are valid, then they are saved into the cell and if the unmap flag is True, the TextField widget will be unmapped.</p>
<p><b>XbaeMatrixDeleteColumns()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixDeleteColumns()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>position;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>num_columns;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>position</i></dt> 
<dd>The column position at which to begin deleting columns. Must be greater than or equal to zero, and (position + num_columns) must be less than or equal to <b>XmNcolumns</b>.</dd> 
<dt><i>num_columns</i></dt> 
<dd>The number of columns to delete from the widget.</dd>
</dl>
<p><b>XbaeMatrixDeleteColumns()</b> allows the application developer to dynamically delete columns from anywhere in the Matrix. Columns will be deleted starting at the column specified by position.</p>
<p><b>XbaeMatrixDeleteRows()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixDeleteRows()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>position;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>num_rows;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An XbaeMatrix widget.</dd> 
<dt><i>position</i></dt> 
<dd>The row position at which to begin deleting rows. Must be greater than or equal to zero, and (position + num_rows) must be less than or equal to <b>XmNrows</b>.</dd> 
<dt><i>num_rows</i></dt> 
<dd>The number of rows to delete from the widget.</dd>
</dl>
<p><b>XbaeMatrixDeleteRows()</b> allows the application developer to dynamically delete rows from anywhere in the Matrix. Rows will be deleted starting at the row specified by position.</p>
<p><b>XbaeMatrixDeselectAll()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixDeselectAll()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixDeselectAll()</b> allows the application developer to programmatically deselect all cells. <b>XbaeMatrixDeselectAll()</b> redraws the cells in normal video. All Booleans in the <b>XmNselectedCells</b> array will be set to False.</p>
<p><b>XbaeMatrixDeselectCell()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixDeselectCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell to deselect.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell to deselect.</dd>
</dl>
<p><b>XbaeMatrixDeselectCell()</b> allows the application developer to programmatically deselect a cell. <b>XbaeMatrixDeselectCell()</b> redraws the cell in normal video. The corresponding Boolean in the <b>XmNselectedCells</b> array will be set to False.</p>
<p><b>XbaeMatrixDeselectColumn()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixDeselectColumn()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column to deselect.</dd>
</dl>
<p><b>XbaeMatrixDeselectColumn()</b> allows the application developer to programmatically deselect a column. <b>XbaeMatrixDeselectColumn()</b> draws the column in normal video. The corresponding Booleans in the <b>XmNselectedCells</b> array will be set to False.</p>
<p><b>XbaeMatrixDeselectRow()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixDeselectRow()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row to deselect.</dd>
</dl>
<p><b>XbaeMatrixDeselectRow()</b> allows the application developer to programmatically deselect a row. <b>XbaeMatrixDeselectRow()</b> draws the row in reverse video (or selectedForeground / selectedBackground if set). The corresponding Booleans in the <b>XmNselectedCells</b> array will be set to False.</p>
<p><b>XbaeMatrixDisableRedisplay()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixDisableRedisplay()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixDisableRedisplay()</b> and <b>XbaeMatrixEnableRedisplay()</b> allow an application to make multiple changes to a matrix without immediate visual updates. When multiple changes are made with redisplay enabled, visual flashing often occurs. These routines help eliminate this problem.</p>
<p><b>XbaeMatrixEditCell()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixEditCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell to be edited.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell to be edited.</dd>
</dl>
<p><b>XbaeMatrixEditCell()</b></p>
<p>allows the application developer to programmatically force a specific cell to be edited. This function will first attempt to commit the edit in the current cell. If the <b>XmNleaveCellCallback</b> callbacks disallow this commit, then <b>XbaeMatrixEditCell()</b> will return. Otherwise the specified cell is scrolled until it is visible. If the specified cell is in a fixed row or column, it cannot be edited and <b>XbaeMatrixEditCell()</b> will return. Next, the callbacks on the <b>XmNenterCellCallback</b> callback list are called for the specified cell to determine it's editability. Then the TextField edit widget is mapped on top of the specified cell.</p>
<p><b>XbaeMatrixEnableRedisplay()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixEnableRedisplay()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>Boolean</td> <td><i>redisplay;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>redisplay</i></dt> 
<dd>Force the matrix to redisplay if True and no other calls to <b>XbaeMatrixDisableRedisplay()</b> have been made.</dd>
</dl>
<p><b>XbaeMatrixDisableRedisplay()</b> and <b>XbaeMatrixEnableRedisplay()</b> allow an application to make multiple changes to a matrix without immediate visual updates. When multiple changes are made with redisplay enabled, visual flashing often occurs. These routines help eliminate this problem.</p>
<p><b>XbaeMatrixEventToXY()</b></p> <table> <tr> <td colspan="3">Boolean XbaeMatrixEventToXY()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>XEvent</td> <td><i>*event; </i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*x;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*y;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>event</i></dt> 
<dd>An X event structure pointer, usually from an XEventHandler function.</dd> 
<dt><i>x</i></dt> 
<dd>The translated x coordinate.</dd> 
<dt><i>y</i></dt> 
<dd>The translated y coordinate.</dd>
</dl>
<p><b>XbaeMatrixEventToXY</b> enables the programmer to determine the x and y values of a given event with respect to the <b>XbaeMatrix</b> widget. The returned values are also adjusted to allow for the <b>XbaeClip</b> widget.</p>
<p><b>XbaeMatrixFirstSelectedCell()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixFirstSelectedCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The first selected row.</dd> 
<dt><i>column</i></dt> 
<dd>The first selected column.</dd>
</dl>
<p><b>XbaeMatrixFirstSelectedCell()</b> allows the application developer to find out which cell is the first selected. The function traverses the <b>XbaeMatrix</b> widget in a left to right, top to bottom manner to determine this value. If no cell is selected, row and column are set to -1.</p>
<p><b>XbaeMatrixFirstSelectedColumn()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixFirstSelectedColumn()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixFirstSelectedColumn()</b> returns the column number of the first selected column in the <b>XbaeMatrix</b> widget. The function traverses the matrix from column 0. A column must be entirely selected for the column to be considered selected. If no column is selected then -1 is returned.</p>
<p><b>XbaeMatrixFirstSelectedRow()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixFirstSelectedRow()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixFirstSelectedRow()</b> returns the row number of the first selected row in the <b>XbaeMatrix</b> widget. The function traverses the matrix from row 0. A row must be entirely selected for the row to be considered selected. If no row is selected then -1 is returned.</p>
<p><b>XbaeMatrixGetCell()</b></p> <table> <tr> <td colspan="3">String XbaeMatrixGetCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose value should be retrieved.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose value should be retrieved.</dd>
</dl>
<p><b>XbaeMatrixGetCell()</b> returns the String value stored in the specified cell. This String should not be freed. To examine many cells, it is more efficient to do an XtGetValues() on <b>XmNcells</b> and examine the values in that array.</p>
<p><b>XbaeMatrixGetCellBackground()</b></p> <table> <tr> <td colspan="3">Pixel XbaeMatrixGetCellBackground()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>A <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose background color should be retrieved.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose background color should be retrieved.  </dd>
</dl><p><b>XbaeMatrixGetCellColor()</b></p> <table> <tr> <td colspan="3">Pixel XbaeMatrixGetCellColor()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>A <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose foreground color should be retrieved.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose foreground color should be retrieved.  </dd>
</dl><p><b>XbaeMatrixGetCellPixmap()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixGetCellPixmap()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>Pixmap</td> <td><i>*pixmap;</i></td> </tr> <tr> <td></td> <td>Pixmap</td> <td><i>*mask;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>A <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose pixmap and mask should be retrieved.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose pixmap and mask should be retrieved.</dd> 
<dt><i>pixmap</i></dt> 
<dd>A pointer to a Pixmap variable, in which the function will store the cell's pixmap.</dd> 
<dt><i>mask</i></dt> 
<dd>A pointer to a Pixmap variable, in which the function will store the cell's pixmap mask.  </dd>
</dl><p><b>XbaeMatrixGetCellTag()</b></p> <table> <tr> <td colspan="3">XmStringTag XbaeMatrixGetCellTag()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>A <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose tag should be retrieved.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell tag should be retrieved.</dd>
</dl>
<p><b>XbaeMatrixGetCellTag</b> returns the font tag of the indicated cell. The application should not modify or free the returned value.</p><p><b>XbaeMatrixGetCellUserData()</b></p> <table> <tr> <td colspan="3">XtPointer XbaeMatrixGetCellUserData()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose data should be retrieved.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose data should be retrieved.</dd>
</dl>
<p><b>XbaeMatrixGetCellUserData()</b> returns a pointer to the data assigned to the cell in the given coordinates. The data should be set using <b>XbaeMatrixSetCellUserData()</b>. If no data is found to be associated with the particular cell, <small>NULL</small> is returned.</p>
<p><b>XbaeMatrixGetColumnWidth()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixGetColumnWidth()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column whose width we're querying.</dd>
</dl>
<p><b>XbaeMatrixGetColumnWidth()</b> is a convenient way to query a column width.</p>
<p><b>XbaeMatrixGetColumnLabel()</b></p> <table> <tr> <td colspan="3">String XbaeMatrixGetColumnLabel()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the label that should be retrieved.</dd>
</dl>
<p><b>XbaeMatrixGetColumnLabel()</b> returns a pointer to the label of the given column. If no column labels exist or the given column is not a valid column <small>NULL</small> is returned. If no data is found to be associated with the particular column, <small>NULL</small> is returned.</p>
<p><b>XbaeMatrixGetColumnUserData()</b></p> <table> <tr> <td colspan="3">XtPointer XbaeMatrixGetColumnUserData()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose data should be retrieved.</dd>
</dl>
<p><b>XbaeMatrixGetColumnUserData()</b> returns a pointer to the data assigned to the given column. The data should be set using <b>XbaeMatrixSetColumnUserData()</b>. If no data is found to be associated with the particular column, <small>NULL</small> is returned.</p>
<p><b>XbaeMatrixGetCurrentCell()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixGetCurrentCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell the ``cursor'' or TextField is in.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell the ``cursor'' or TextField is in.</dd>
</dl>
<p><b>XbaeMatrixGetCurrentCell()</b> allows the application developer to determine what cell is being edited or has focus.</p>
<p><b>XbaeMatrixGetEventRowColumn()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixGetEventRowColumn()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>XEvent</td> <td><i>*event;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>event</i></dt> 
<dd>An X event structure pointer. This is usually from an XEventHandler function. It can be either a button or a key event.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell the ``cursor'' or TextField is in.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell the ``cursor'' or TextField is in.</dd>
</dl>
<p><b>XbaeMatrixGetEventRowColumn()</b> allows the application developer to determine what cell corresponds to an (x, y) in an event. If the (x, y) of the event is a legal cell, row and column are set and True is returned. However, if the (x, y) is not over a cell, False is returned, and row and column will have undefined values.</p>
<p><b>XbaeMatrixGetNumSelected()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixGetNumSelected()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixGetNumSelected()</b> returns the number of cells that are currently selected in the given matrix. The widget maintains an internal variable as cells are selected and deselected so a complete traversal of the widget is avoided.</p>
<p><b>XbaeMatrixGetRowHeight()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixGetRowHeight()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row whose height we query.</dd>
</dl>
<p><b>XbaeMatrixGetRowHeight()</b> is a convenient way to query a row height.</p>
<p><b>XbaeMatrixGetRowLabel()</b></p> <table> <tr> <td colspan="3">String XbaeMatrixGetRowLabel()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the label that should be retrieved.</dd>
</dl>
<p><b>XbaeMatrixGetRowLabel()</b> returns a pointer to the label of the given row. If no row labels exist or the given row is not a valid row <small>NULL</small> is returned.</p>
<p><b>XbaeMatrixGetRowUserData()</b></p> <table> <tr> <td colspan="3">XtPointer XbaeMatrixGetRowUserData()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose data should be retrieved.</dd>
</dl>
<p><b>XbaeMatrixGetRowUserData()</b> returns a pointer to the data assigned to the given row. The data should be set using <b>XbaeMatrixSetRowUserData()</b>. If no data is found to be associated with the particular row, <small>NULL</small> is returned.</p>
<p><b>XbaeMatrixGetXmColumnLabel()</b></p> <table> <tr> <td colspan="3">XmString XbaeMatrixGetXmColumnLabel()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the xmLabel that should be retrieved.</dd>
</dl>
<p><b>XbaeMatrixGetXmColumnLabel()</b> returns a pointer to the xmLabel of the given column. If no xmColumnLabels exist or the given column is not a valid column <small>NULL</small> is returned. If no data is found to be associated with the particular column, <small>NULL</small> is returned.</p>
<p><b>XbaeMatrixGetXmRowLabel()</b></p> <table> <tr> <td colspan="3">XmString XbaeMatrixGetXmRowLabel()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the xmLabel that should be retrieved.</dd>
</dl>
<p><b>XbaeMatrixGetXmRowLabel()</b> returns a pointer to the xmLabel of the given row. If no xmRowLabels exist or the given row is not a valid row <small>NULL</small> is returned. If no data is found to be associated with the particular row, <small>NULL</small> is returned.</p>
<p><b>XbaeMatrixHighlightCell()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixHighlightCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell to highlight.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell to highlight.</dd>
</dl>
<p><b>XbaeMatrixHighlightCell()</b> allows the application developer to programmatically highlight a cell. <b>XbaeMatrixHighlightCell()</b> draws the highlight around the cell. The corresponding unsigned char in the <b>XmNhighlightedCells</b> array will be have its <b>HighlightCell</b> bit set.</p>
<p><b>XbaeMatrixHighlightColumn()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixHighlightColumn()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column to highlight.</dd>
</dl>
<p><b>XbaeMatrixHighlightColumn()</b> allows the application developer to programmatically highlight a column. <b>XbaeMatrixHighlightColumn()</b> draws the highlight around the column if <b>XmNgridType</b> is <b>XmGRID_COLUMN_SHADOW</b> or from around each cell in the column otherwise. The corresponding unsigned chars in the <b>XmNhighlightedCells</b> array will be have its <b>HighlightColumn</b> or <b>HighlightOther</b> bit set, depending on whether <b>XmNgridType</b> is set to <b>XmGRID_COLUMN_SHADOW</b> or not.</p>
<p><b>XbaeMatrixHighlightRow()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixHighlightRow()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row to highlight.</dd>
</dl>
<p><b>XbaeMatrixHighlightRow()</b> allows the application developer to programmatically highlight a row. <b>XbaeMatrixHighlightRow()</b> draws the highlight around the row if <b>XmNgridType</b> is <b>XmGRID_ROW_SHADOW</b> or from around each cell in the row otherwise. The corresponding unsigned chars in the <b>XmNhighlightedCells</b> array will be have its <b>HighlightRow</b> or <b>HighlightOther</b> bit set, depending on whether <b>XmNgridType</b> is set to <b>XmGRID_ROW_SHADOW</b> or not.</p>
<p><b>XbaeMatrixIsCellSelected()</b></p> <table> <tr> <td colspan="3">Boolean XbaeMatrixIsCellSelected()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell to check.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell to check.</dd>
</dl>
<p><b>XbaeMatrixIsCellSelected()</b> allows the application developer to determine whether or not a particular cell is selected. The function returns True if the cell is selected and False otherwise.</p>
<p><b>XbaeMatrixIsCellVisible()</b></p> <table> <tr> <td colspan="3">Boolean XbaeMatrixIsCellVisible()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell to check.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell to check.</dd>
</dl>
<p><b>XbaeMatrixIsCellVisible()</b> allows the application developer to determine whether or not a particular cell is in the visible area of the <b>XbaeMatrix</b> widget. The function returns True if the cell is visible and False otherwise.</p>
<p><b>XbaeMatrixIsColumnSelected()</b></p> <table> <tr> <td colspan="3">Boolean XbaeMatrixIsColumnSelected()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the matrix to check.</dd>
</dl>
<p><b>XbaeMatrixIsColumnSelected()</b> allows the application developer to determine whether or not a particular column is selected. The function returns True if the column is selected and False otherwise. A column must be selected in its entirety for <b>XbaeMatrixIsColumnSelected()</b> to return True.</p>
<p><b>XbaeMatrixIsColumnVisible()</b></p> <table> <tr> <td colspan="3">Boolean XbaeMatrixIsColumnVisible()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the matrix to check.</dd>
</dl>
<p><b>XbaeMatrixIsColumnVisible()</b> allows the application developer to determine whether or not a particular column is in the visible area of the <b>XbaeMatrix</b> widget. The function returns True if the column is visible and False otherwise.</p>
<p><b>XbaeMatrixIsRowSelected()</b></p> <table> <tr> <td colspan="3">Boolean XbaeMatrixIsRowSelected()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the matrix to check.</dd>
</dl>
<p><b>XbaeMatrixIsRowSelected()</b> allows the application developer to determine whether or not a particular row is selected. The function returns True if the row is selected and False otherwise. A row must be selected in its entirety for <b>XbaeMatrixIsRowSelected()</b> to return True.</p>
<p><b>XbaeMatrixIsRowVisible()</b></p> <table> <tr> <td colspan="3">Boolean XbaeMatrixIsRowVisible()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the matrix to check.</dd>
</dl>
<p><b>XbaeMatrixIsRowVisible()</b> allows the application developer to determine whether or not a particular row is in the visible area of the <b>XbaeMatrix</b> widget. The function returns True if the row is visible and False otherwise.</p>
<p><b>XbaeMatrixMakeCellVisible()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixMakeCellVisible()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row to scroll into the visible area of the matrix.</dd> 
<dt><i>column</i></dt> 
<dd>The column to scroll into the visible area of the matrix.</dd>
</dl>
<p><b>XbaeMatrixMakeCellVisible()</b> allows a cell to be programmatically scrolled into the visible area of the <b>XbaeMatrix</b> widget. By calling this function, the <b>XmNselectScrollVisible</b> resource is ignored. For a more accurate cell location after scrolling, the programmer should use the <b>XmNleftColumn</b>and<b>XmNtopRow</b> resources.</p>
<p><b>XbaeMatrixNumRows()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixNumRows()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixNumRows()</b> returns the number of rows in the given matrix.</p>

<p><b>XbaeMatrixNumColumns()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixNumColumns()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixNumColumns()</b> returns the number of columns in the given matrix.</p>
<p><b>XbaeMatrixNumRows()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixNumRows()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixNumRows()</b> returns the number of rows in the given matrix.</p>
<p><b>XbaeMatrixRefresh()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixRefresh()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixRefresh()</b> allows the application developer to force the widget to redraw itself. This might be used when the programmer knows the widget's values have changed, but the widget has not detected the change. For example, the quickest way to swap the values of 2 rows would be to do an XtGetValues on <b>XmNcells</b>, swap the values of the 2 rows, and then do an XtSetValues on <b>XmNcells</b> with the same StringTable variable. Because of the way the Intrinsics work, the widget will not see this change and will display the old values until a redraw is preformed because of a resize or scroll event (assuming no other change in the XtSetValues caused a redraw). Calling <b>XbaeMatrixRefresh()</b> will cause the correct values to be drawn and overcome this limitation in the Intrinsics. While this function should rarely be needed, it is provided ``just in case''.</p>
<p><b>XbaeMatrixRefreshCell()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixRefreshCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell to redraw.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell to redraw.</dd>
</dl>
<p><b>XbaeMatrixRefreshCell()</b> allows the application developer to redraw a specific cell of the matrix. This function is particularly useful when used with the <b>XbaeMatrixDrawCellCallback</b> as it allows updates of the data without an explicit expose event.</p>
<p><b>XbaeMatrixRefreshColumn()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixRefreshColumn()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the matrix to redraw.</dd>
</dl>
<p><b>XbaeMatrixRefreshColumn()</b> allows the application developer to efficiently redraw a specific column <br/> of the matrix.</p>
<p><b>XbaeMatrixRefreshRow()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixRefreshRow()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the matrix to redraw.</dd>
</dl>
<p><b>XbaeMatrixRefreshRow()</b> allows the application developer to efficiently redraw a specific row <br/> of the matrix.</p>
<p><b>XbaeMatrixRowColToXY()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixRowColToXY()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*x;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*y;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row the of the cell in question.</dd> 
<dt><i>column</i></dt> 
<dd>The column the of the cell in question.</dd> 
<dt><i>x</i></dt> 
<dd>The x coordinate returned that represents the left coordinates of the given cell.</dd> 
<dt><i>y</i></dt> 
<dd>The y coordinate returned that represents the upper coordinates of the given cell.</dd>
</dl>
<p><b>XbaeMatrixRowColToXY()</b> allows the application developer to determine the coordinates of the upper left corner of a given cell. If the given widget is not an <b>XbaeMatrix</b> widget, False will be returned and the values of x and y will be undefined. This function is useful for drag and drop calculations.</p>
<p><b>XbaeMatrixSelectAll()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSelectAll()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixSelectAll()</b> allows the application developer to programmatically select all cells. <b>XbaeMatrixSelectAll()</b> redraws the cells in reverse video. All Booleans in the <b>XmNselectedCells</b> array will be set to True.</p>
<p><b>XbaeMatrixSelectCell()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSelectCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell to select.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell to select.</dd>
</dl>
<p><b>XbaeMatrixSelectCell()</b> allows the application developer to programmatically select a cell. <b>XbaeMatrixSelectCell()</b> first scrolls the specified cell until it is visible, and then draws the cell in reverse video (or selectedForeground / selectedBackground if set). <br/> The corresponding Boolean in the <b>XmNselectedCells</b> array will be set to True.</p>
<p><b>XbaeMatrixSelectColumn()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSelectColumn()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column to select.</dd>
</dl>
<p><b>XbaeMatrixSelectColumn()</b> allows the application developer to programmatically select a column. <b>XbaeMatrixSelectColumn()</b> first scrolls the specified column until it is visible, and then draws the column in reverse video (or selectedForeground / selectedBackground if set). The corresponding Booleans in the <b>XmNselectedCells</b> array will be set to True.</p>
<p><b>XbaeMatrixSelectRow()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSelectRow()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row to select.</dd>
</dl>
<p><b>XbaeMatrixSelectRow()</b> allows the application developer to programmatically select a row. <b>XbaeMatrixSelectRow()</b> first scrolls the specified row until it is visible, and then draws the row in reverse video (or selectedForeground / selectedBackground if set). The corresponding Booleans in the <b>XmNselectedCells</b> array will be set to True.</p>
<p><b>XbaeMatrixSetCell()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>const</td> <td><i>String value;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose value should be set.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose value should be set.</dd> 
<dt><i>value</i></dt> 
<dd>The new value to set this cell to.</dd>
</dl>
<p><b>XbaeMatrixSetCell()</b> allows the application developer to programmatically set the value of the specified cell. To set the values of many cells, it may be more efficient to do an XtSetValues() on the <b>XmNcells</b> resource.</p>
<p><b>XbaeMatrixSetCellBackground()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetCellBackground()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>Pixel</td> <td><i>color;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose backgroundshould be set.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose background should be set.</dd> 
<dt><i>color</i></dt> 
<dd>The new color to which to set this cell's background.</dd>
</dl>
<p><b>XbaeMatrixSetCellBackground()</b> is a convenient way to specify and modify the <b>XmNcellBackgrounds</b> resource when changing the background of a single cell. If <b>XmNcellBackgrounds</b> is <small>NULL,</small> then <b>XbaeMatrixSetCellBackground()</b> will create a Pixel table initialized to <b>XmNforeground</b> except for the cell specified in it's arguments. If <b>XmNcellBackgrounds</b> is not <small>NULL,</small> then <b>XbaeMatrixSetCellBackground()</b> will changed the specified cell in that resource to the specified color.</p>
<p><b>XbaeMatrixSetCellColor()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetCellColor()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>Pixel</td> <td><i>color;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose color should be set.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose color should be set.</dd> 
<dt><i>color</i></dt> 
<dd>The new color to which to set this cell.</dd>
</dl>
<p><b>XbaeMatrixSetCellColor()</b> is a convenient way to specify and modify the <b>XmNcolors</b> resource when changing the color of a single cell. If <b>XmNcolors</b> is <small>NULL,</small> then <b>XbaeMatrixSetCellColor()</b> will create a Pixel table initialized to <b>XmNforeground</b> except for the cell specified in it's arguments. If <b>XmNcolors</b> is not <small>NULL,</small> then <b>XbaeMatrixSetCellColor()</b> will changed the specified cell in that resource to the specified color.</p>
<p><b>XbaeMatrixSetCellPixmap()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetCellPixmap()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>Pixmap</td> <td><i>pixmap;</i></td> </tr> <tr> <td></td> <td>Pixmap</td> <td><i>mask;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>A <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose pixmap and mask should be set.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose pixmap and mask should be set.</dd> 
<dt><i>pixmap</i></dt> 
<dd>the function will store the contents of this Pixmap variable</dd> 
<dt><i>mask</i></dt> 
<dd>the function will store the contents of this variable as the pixmap mask</dd>
</dl>
<p><b>XbaeMatrixSetCellPixmap</b> will set the pixmap and the associated mask of the indicated cell. If the row or column are out of bounds, or the widget is not an <b>XbaeMatrix</b> widget, then nothing is changed; this erroneous condition is silently ignored.</p>
<p><b>XbaeMatrixSetCellShadow()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetCellShadow()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>unsigned char</td> <td><i>shadow_type;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose shadow should be set.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose shadow should be set.</dd> 
<dt><i>shadow_type</i></dt> 
<dd>The value to which to set the cells shadow</dd>
</dl>
<p><b>XbaeMatrixSetShadow()</b> allows the application developer to programmatically set the shadow of a specified cell.</p>
<p><b>XbaeMatrixSetCellTag()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetCellTag()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>XmStringTag</td> <td><i>tag;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose tag should be set.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose tag should be set.</dd> 
<dt><i>tag</i></dt> 
<dd>The value to which to set the cells tag</dd>
</dl>
<p><b>XbaeMatrixSetTag()</b> allows the application developer to programmatically set the font tag of a specified cell. This value is copied (quarkified).</p>
<p><b>XbaeMatrixSetCellUserData()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetCellUserData()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>XtPointer</td> <td><i>data;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell whose value should be set.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell whose value should be set.</dd> 
<dt><i>data</i></dt> 
<dd>A pointer to a user defined data area.</dd>
</dl>
<p><b>XbaeMatrixSetCellUserData()</b> allows the application developer to programmatically set the user data of a specified cell. To set the data value of many cells, it may be more efficient to do an XtSetValues() on the <b>XmNcellUserData</b> resource. This resource is copied.</p>
<p><b>XbaeMatrixSetCellWidget()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetCellWidget(w, row, column, widget) </td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>Widget</td> <td><i>widget;</i></td> </tr>
</table>
<p><b>XbaeMatrixSetCellWidget()</b> is a function to attach a widget to a matrix cell. The cell is selected by specifying its <b>row</b> and <b>column ,</b> <b>widget</b> is the cell widget to be associated with that cell. XbaeMatrix will manage the cell widget's position and size so it is displayed inside the cell at all times, including when scrolling.</p>
<p>Using a NULL <b>widget</b> removes the link between a widget and its cell. Only one widget can be in a cell, a widget should also be in only one cell at a time.</p>
<p><b>XbaeMatrixSetCellWidget()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetCellWidget(w, row, column, widget) </td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>Widget</td> <td><i>widget;</i></td> </tr>
</table>
<p><b>XbaeMatrixSetCellWidget()</b> is a function to attach a widget to a matrix cell. The cell is selected by specifying its <b>row</b> and <b>column ,</b> <b>widget</b> is the cell widget to be associated with that cell. XbaeMatrix will manage the cell widget's position and size so it is displayed inside the cell at all times, including when scrolling.</p>
<p>Using a NULL <b>widget</b> removes the link between a widget and its cell. Only one widget can be in a cell, a widget should also be in only one cell at a time.</p>
<p><b>XbaeMatrixSetColumnBackgrounds()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetColumnBackgrounds()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>position;</i></td> </tr> <tr> <td></td> <td>Pixel</td> <td><i>*colors;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>num_colors;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>position</i></dt> 
<dd>The column position at which to begin applying the new backgrounds. Must be greater than or equal to zero, and (position + num_colors) must be less than or equal to <b>XmNcolumns</b>.</dd> 
<dt><i>colors</i></dt> 
<dd>Points to an array of Pixel. These specify the backgrounds for the cells in the specified columns. The colors array must have num_colors elements.</dd> 
<dt><i>num_colors</i></dt> 
<dd>The number of colors in the colors array.</dd>
</dl>
<p><b>XbaeMatrixSetColumnBackgrounds()</b> is a convenient way to specify and modify the <b>XmNcellBackgrounds</b> resource when setting the background of an entire column or columns. If <b>XmNcellBackgrounds</b> is <small>NULL,</small> then <b>XbaeMatrixSetColumnBackgrounds()</b> will create a Pixel table initialized to <b>XmNforeground</b> except for the columns specified in it's arguments. If <b>XmNcellBackgrounds</b> is not <small>NULL,</small> then <b>XbaeMatrixSetColumnBackgrounds()</b> will changed the specified columns in that resource to the specified colors.</p>
<p><b>XbaeMatrixSetColumnColors()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetColumnColors()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>position;</i></td> </tr> <tr> <td></td> <td>Pixel</td> <td><i>*colors;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>num_colors;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>position</i></dt> 
<dd>The column position at which to begin applying the new colors. Must be greater than or equal to zero, and (position + num_colors) must be less than or equal to <b>XmNcolumns</b>.</dd> 
<dt><i>colors</i></dt> 
<dd>Points to an array of Pixel. These specify the colors for the cells in the specified columns. The colors array must have num_colors elements.</dd> 
<dt><i>num_colors</i></dt> 
<dd>The number of colors in the colors array.</dd>
</dl>
<p><b>XbaeMatrixSetColumnColors()</b> is a convenient way to specify and modify the <b>XmNcolors</b> resource when setting the color of an entire column or columns. If <b>XmNcolors</b> is <small>NULL,</small> then <b>XbaeMatrixSetColumnColors()</b> will create a Pixel table initialized to <b>XmNforeground</b> except for the columns specified in it's arguments. If <b>XmNcolors</b> is not <small>NULL,</small> then <b>XbaeMatrixSetColumnColors()</b> will changed the specified columns in that resource to the specified colors.</p>
<p><b>XbaeMatrixSetColumnWidth()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetColumnWidth()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>width;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column whose width we'll be changing.</dd> 
<dt><i>width</i></dt> 
<dd>The new width of this column. A column width can be 0 to hide a column.</dd>
</dl>
<p><b>XbaeMatrixSetColumnWidth()</b> is a convenient way to change the width of a column without the need to allocate an array with column width numbers. Passing -1 as the new width will reset the column width to the default value.</p>
<p><b>XbaeMatrixSetColumnLabel()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetColumnLabel()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>String</td> <td><i>value;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the label is to be set.</dd> 
<dt><i>value</i></dt> 
<dd>The new value of the label.</dd>
</dl>
<p><b>XbaeMatrixSetColumnLabel()</b> allows the application developer to programmatically change the label of a specified column.</p>
 <p><br/>
<b>XbaeMatrixSetColumnShadow()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetColumnShadow()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>unsidned char</td> <td><i>shadow_type;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column for which the shadow to be set.</dd> 
<dt><i>shadow_type</i></dt> 
<dd>The new value of the shadow.</dd>
</dl>
<p><b>XbaeMatrixSetColumnShadow()</b> allows the application developer to programmatically change the shadow of a specified column.</p>
<p><b>XbaeMatrixSetColumnUserData()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetColumnUserData()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>XtPointer</td> <td><i>data;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column whose value should be set.</dd> 
<dt><i>data</i></dt> 
<dd>A pointer to a user defined data area.</dd>
</dl>
<p><b>XbaeMatrixSetColumnUserData()</b> allows the application developer to programmatically associate user data for the specified column.</p>
<p><b>XbaeMatrixSetRowBackgrounds()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetRowBackgrounds()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>position;</i></td> </tr> <tr> <td></td> <td>Pixel</td> <td><i>*colors;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>num_colors;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>position</i></dt> 
<dd>The row position at which to begin applying the new colors. Must be greater than or equal to zero, and (position + num_colors) must be less than or equal to <b>XmNrows</b>.</dd> 
<dt><i>colors</i></dt> 
<dd>Points to an array of Pixel. These specify the backgrounds for the cells in the specified rows. The colors array must have num_colors elements.</dd> 
<dt><i>num_colors</i></dt> 
<dd>The number of colors in the colors array.</dd>
</dl>
<p><b>XbaeMatrixSetRowBackgrounds()</b> is a convenient way to specify and modify the <b>XmNcellBackgrounds</b> resource when setting the background of an entire row or rows. If <b>XmNcellBackgrounds</b> is <small>NULL,</small> then <b>XbaeMatrixSetRowBackgrounds()</b> will create a Pixel table initialized to <b>XmNforeground</b> except for the rows specified in it's arguments. If <b>XmNcellBackgrounds</b> is not <small>NULL,</small> then <b>XbaeMatrixSetRowBackgrounds()</b> will changed the specified rows in that resource to the specified colors.</p>
<p><b>XbaeMatrixSetRowColors()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetRowColors()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>position;</i></td> </tr> <tr> <td></td> <td>Pixel</td> <td><i>*colors;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>num_colors;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>position</i></dt> 
<dd>The row position at which to begin applying the new colors. Must be greater than or equal to zero, and (position + num_colors) must be less than or equal to <b>XmNrows</b>.</dd> 
<dt><i>colors</i></dt> 
<dd>Points to an array of Pixel. These specify the colors for the cells in the specified rows. The colors array must have num_colors elements.</dd> 
<dt><i>num_colors</i></dt> 
<dd>The number of colors in the colors array.</dd>
</dl>
<p><b>XbaeMatrixSetRowColors()</b> is a convenient way to specify and modify the <b>XmNcolors</b> resource when setting the color of an entire row or rows. If <b>XmNcolors</b> is <small>NULL,</small> then <b>XbaeMatrixSetRowColors()</b> will create a Pixel table initialized to <b>XmNforeground</b> except for the rows specified in it's arguments. If <b>XmNcolors</b> is not <small>NULL,</small> then <b>XbaeMatrixSetRowColors()</b> will changed the specified rows in that resource to the specified colors.</p>
<p><b>XbaeMatrixSetRowHeight()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetRowHeight()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>height;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row whose height we'll be changing.</dd> 
<dt><i>height</i></dt> 
<dd>The new height of this row. A row height can be 0 to hide a row.</dd>
</dl>
<p><b>XbaeMatrixSetRowHeight()</b> is a convenient way to change the height of a row without the need to allocate an array with row height numbers. Passing -1 as the new height will reset the row's height to the default value.</p>
<p><b>XbaeMatrixSetRowLabel()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetRowLabel()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>String</td> <td><i>value;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the label is to be set.</dd> 
<dt><i>value</i></dt> 
<dd>The new value of the label.</dd>
</dl>
<p><b>XbaeMatrixSetRowLabel()</b> allows the application developer to programmatically change the label of the specified row.</p>
<p><b>XbaeMatrixSetRowShadow()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetRowShadow()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>unsigned char</td> <td><i>shadow_type;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row whose shadow should be set.</dd> 
<dt><i>shadow_type</i></dt> 
<dd>The value of the new shadow.</dd>
</dl>
<p><b>XbaeMatrixSetRowShadow()</b> allows the application developer to programmatically change the shadow for the specified row.</p>
<p><b>XbaeMatrixSetRowUserData()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetRowUserData()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>XtPointer</td> <td><i>data;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row whose value should be set.</dd> 
<dt><i>data</i></dt> 
<dd>A pointer to a user defined data area.</dd>
</dl>
<p><b>XbaeMatrixSetRowUserData()</b> allows the application developer to programmatically associate user data for the specified row.</p>
<p><b>XbaeMatrixSetXmColumnLabel()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetXmColumnLabel()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr> <tr> <td></td> <td>XmString</td> <td><i>value;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the xmLabel is to be set.</dd> 
<dt><i>value</i></dt> 
<dd>The new value of the xmLabel.</dd>
</dl>
<p><b>XbaeMatrixSetXmColumnLabel()</b> allows the application developer to programmatically change the xmLabel of a specified column.</p>

<p><b>XbaeMatrixSetXmRowLabel()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSetXmRowLabel()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>XmString</td> <td><i>value;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the xmLabel is to be set.</dd> 
<dt><i>value</i></dt> 
<dd>The new value of the xmLabel.</dd>
</dl>
<p><b>XbaeMatrixSetXmRowLabel()</b> allows the application developer to programmatically change the xmLabel of a specified row.</p>
<p><b>XbaeMatrixSortColumns()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSortColumns()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>(*proc)(Widget, int, int, void *);</i></td> </tr> <tr> <td></td> <td>void</td> <td><i>*user_data;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>proc</i></dt> 
<dd>a pointer to a function that can compare columns.</dd> 
<dt><i>user_data</i></dt> 
<dd>a pointer the application can use for its own needs.</dd>
</dl>
<p><b>XbaeMatrixSortColumns</b> allows you to sort the columns in the <b>XbaeMatrix</b> widget according to criteria determined by the <b>proc</b> function. The <b>proc</b> function should have the above signature and functionality as demanded by the <b><a href="/docs/linux/man/3-qsort/">qsort</a>(3)</b> function. It will be called with a the matrix being sorted, the indices of two columns to compare and the user_data pointer <b>XbaeMatrixSortColumns</b> was called with. It should return -1, 0, or 1 as appropriate. It is guaranteed that the matrix does not change while sorting and the necessary reordering will only take place after the last call to proc has been made.</p>
<p><b>XbaeMatrixSortRows()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixSortRows()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>(*proc)(Widget, int, int, void *);</i></td> </tr> <tr> <td></td> <td>void</td> <td><i>*user_data;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>proc</i></dt> 
<dd>a pointer to a function that can compare rows.</dd> 
<dt><i>user_data</i></dt> 
<dd>a pointer the application can use for its own needs.</dd>
</dl>
<p><b>XbaeMatrixSortRows</b> allows you to sort the rows in the <b>XbaeMatrix</b> widget according to criteria determined by the <b>proc</b> function. The <b>proc</b> function should have the above signature and functionality as demanded by the <b><a href="/docs/linux/man/3-qsort/">qsort</a>(3)</b> function. It will be called with the matrix being sorted, the indices of two rows to compare and the user_data pointer <b>XbaeMatrixSortRows</b> was called with. It should return -1, 0, or 1 as appropriate. It is guaranteed that the matrix does not change while sorting and the necessary reordering will only take place after the last call to proc has been made.</p>
<p><b>XbaeMatrixUnhighlightAll()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixUnhighlightAll()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixUnhighlightAll()</b> allows the application developer to programmatically unhighlight all cells. <b>XbaeMatrixUnhighlightAll()</b> erases the highlight from all cells. All unsigned chars in the <b>XmNhighlightedCells</b> array will be set to <b>HighlightNone</b>.</p>
<p><b>XbaeMatrixUnhighlightCell()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixUnhighlightCell()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row of the cell to unhighlight.</dd> 
<dt><i>column</i></dt> 
<dd>The column of the cell to unhighlight.</dd>
</dl>
<p><b>XbaeMatrixUnhighlightCell()</b> allows the application developer to programmatically unhighlight a cell. <b>XbaeMatrixUnhighlightCell()</b> erases the highlight from the cell. The corresponding unsigned char in the <b>XmNhighlightedCells</b> array will be have its <b>HighlightCell</b> bit cleared.</p>
<p><b>XbaeMatrixUnhighlightColumn()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixUnhighlightColumn()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>column</i></dt> 
<dd>The column to unhighlight.</dd>
</dl>
<p><b>XbaeMatrixUnhighlightColumn()</b> allows the application developer to programmatically unhighlight a column. <b>XbaeMatrixUnhighlightColumn()</b> erases the highlight from around the column if <b>XmNgridType</b> is <b>XmGRID_COLUMN_SHADOW</b> or from around each cell in the column otherwise. The corresponding unsigned chars in the <b>XmNhighlightedCells</b> array will be have its <b>HighlightColumn</b> or <b>HighlightOther</b> bit cleared, depending on whether <b>XmNgridType</b> is set to <b>XmGRID_COLUMN_SHADOW</b> or not.</p>
<p><b>XbaeMatrixUnhighlightRow()</b></p> <table> <tr> <td colspan="3">void XbaeMatrixUnhighlightRow()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>row;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>row</i></dt> 
<dd>The row to unhighlight.</dd>
</dl>
<p><b>XbaeMatrixUnhighlightRow()</b> allows the application developer to programmatically unhighlight a row. <b>XbaeMatrixUnhighlightRow()</b> erases the highlight from around the row if <b>XmNgridType</b> is <b>XmGRID_ROW_SHADOW</b> or from around each cell in the row otherwise. The corresponding unsigned chars in the <b>XmNhighlightedCells</b> array will be have its <b>HighlightRow</b> or <b>HighlightOther</b> bit cleared, depending on whether <b>XmNgridType</b> is set to <b>XmGRID_ROW_SHADOW</b> or not.</p>
<p><b>XbaeMatrixVisibleCells()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixVisibleCells()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*top_row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*bottom_row;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*left_column;</i></td> </tr> <tr> <td></td> <td>int</td> <td><i>*right_column;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd> 
<dt><i>top_row</i></dt> 
<dd>The first row that is currently visible in the matrix.</dd> 
<dt><i>bottom_row</i></dt> 
<dd>The last row that is currently visible in the matrix.</dd> 
<dt><i>left_column</i></dt> 
<dd>The leftmost column that is currently visible in the matrix.</dd> 
<dt><i>right_column</i></dt> 
<dd>The rightmost column that is currently visible in the matrix.</dd>
</dl>
<p><b>XbaeMatrixVisibleCells()</b> allows the the application developer to obtain the currently visible portion of the <b>XbaeMatrix</b> <i>w</i>.</p>
<p><b>XbaeMatrixVisibleColumns()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixVisibleColumns()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixVisibleColumns()</b> allows the the application developer to programmatically check how many columns are currently displayed in the <b>XbaeMatrix</b> <i>w</i>. A partially visible column will be declared an entire column.</p>
<p><b>XbaeMatrixVisibleRows()</b></p> <table> <tr> <td colspan="3">int XbaeMatrixVisibleRows()</td> </tr> <tr> <td></td> <td>Widget</td> <td><i>w;</i></td> </tr>
</table>

<dl> 
<dt><i>w</i></dt> 
<dd>An <b>XbaeMatrix</b> widget.</dd>
</dl>
<p><b>XbaeMatrixVisibleRows()</b> allows the the application developer to programmatically check how many rows are currently displayed in the <b>XbaeMatrix</b> <i>w</i>. A partially visible row will be declared an entire row.</p>

<p><b>XbaeGetVersionNum()</b></p> <table> <tr> <td colspan="3">int XbaeGetVersionNum()</td> </tr>
</table>

<p><b>XbaeGetVersionNum()</b> is a function that returns the numeric representation of the version of the Xbae library that your program is working with. This is the run-time version of the Xbae widgets, where <b>XbaeVersion</b> is a macro that represents the compile-time version.</p>
<p>The numeric representation is a simple calculation based on the major, minor, and pico numbers representing an Xbae widget release. E.g. version 4.8.1 would be represented as 40801.</p>
<p>Releases prior to 4.8.0 didn't have this functionality.</p><p><b>XbaeGetVersionText()</b></p> <table> <tr> <td colspan="3">char * XbaeGetVersionText()</td> </tr>
</table>

<p><b>XbaeGetVersionText()</b> is a function that returns the textual representation of the version of the Xbae library that your program is working with. This is the run-time version of the Xbae widgets, where <b>XbaeVersionTxt</b> is a macro that represents the compile-time version.</p> 

 <h2>Additional Behavior</h2>
<p>Using XtSetValues to set the Matrix's <b>XmNwidth</b> resource to 0 will cause it to recompute it's horizontal size. It will request a new size which results in <b>XmNvisibleColumns</b> columns being displayed. If <b>XmNvisibleColumns</b> is 0, then it will request a new size such that it does not need a horizontal ScrollBar (full horizontal size).</p>
<p>Using XtSetValues to set the Matrix's <b>XmNheight</b> resource to 0 will cause it to recompute it's vertical size. It will request a new size which results in <b>XmNvisibleRows</b> rows being displayed. If <b>XmNvisibleRows</b> is 0, then it will request a new size such that it does not need a vertical ScrollBar (full vertical size).</p>
<p>An XtSetValues on <b>XmNvisibleRows</b> will cause the Matrix to request a new size which results in <b>XmNvisibleRows</b> non-fixed rows being displayed, only if the new value is different than the old one.</p>
<p>An XtSetValues on <b>XmNvisibleColumns</b> will cause the Matrix to request a new size which results in the first <b>XmNvisibleColumns</b> non-fixed columns being displayed, only if the new value is different than the old one.</p>
<p>An XtSetValues on any other resource will not result in a request for a new size. Setting other resources in conjunction with setting <b>XmNwidth</b> and/or <b>XmNheight</b> to 0 allows for more control of the Matrix's geometry.</p>
<p>An XtSetValues setting <b>XmNrowLabelWidth</b> to 0 will cause <b>XmNrowLabelWidth</b> to be set to the width of the longest row label.</p>
 <h2>Virtual Bindings</h2>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b>VirtualBindings(3X)</b>.</p> <h2>AUTHOR</h2>
<p><b>Andrew Wason</b> (aw@bae.bellcore.com) of Bellcore, Piscataway NJ, wrote the original version of the Xbae widgets. His final release of the widgets was version 3.8.</p>
<p><b>Kevin Brannen</b> (kbrannen@metronet.com) took over maintainership following Andrew Wason's departure and released version 4.0.</p>
<p><b>Andrew Lister</b> (lister@db.com) maintained from 1995 to 1999.</p> <h2>SPECIAL THANKS</h2>
<p>Andrew Wason for the original idea and source code. <br/> Jay Schmidgall for his contributions. <br/> Nick Banyard for providing the multibyte extensions. <br/> Callum Gibson for the pattern parsing in the XbaeInput widget. <br/> Sascha Goebel for debugging the scroll-per-pixel code. <br/> Tobias Oed for lots of code cleanup and debugging. <br/> The people from Arcad Systemhaus for code submission for XbaeMatrixSort and a couple of related functionalities, and easier pixmap support.</p> <h2>RELEASE</h2>
<p>This document describes XbaeMatrix, version 4.60.4.</p> <h2>SEE ALSO</h2>
<p><b>Core(3X), Composite(3X), XmManager(3X), XmScrollBar(3X), XbaeInput(3X),</b> XmText(3X)</p> <h2>Notice of Limitation</h2>
<p>Bellcore, previous and current maintainers of the Xbae widgets (collectively 'authors') provide this information solely to professionals who have the appropriate degree of experience to understand and interpret its contents in accordance with generally accepted engineering or other professional standards and applicable regulations. No recommendations as to products or vendors is made or should be implied.</p>
<p>While the information contained herein has been prepared from sources deemed to be reliable, the authors reserve the right to revise the information without notice, but has no obligation to do so. Unless the recipient has been expressly granted a license by Bellcore under separate applicable written agreement with Bellcore, no license, expressed or implied, is granted under any patents, copyrights or other intellectual property rights. Use of the information is at your discretion and shall not be deemed an inducement by Bellcore to infringe any existing or later-issued patent, copyrights or other intellectual property right.</p>
<p>THE AUTHORS MAKE NO REPRESENTATIONS AND EXTENDS NO WARRANTIES, EXPRESS OR IMPLIED, WITH RESPECT TO THE INFORMATION, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR ANY PARTICULAR PURPOSE, AND THE WARRANTY AGAINST INFRINGEMENT OF PATENTS OR OTHER INTELLECTUAL PROPERTY RIGHTS. THE INFORMATION IS PROVIDED ``AS IS'', AND IN NO EVENT SHALL THE AUTHORS OR ANY OF ITS AFFILIATES BE LIABLE FOR ANY DAMAGES, INCLUDING ANY LOST PROFITS OR OTHER INCIDENTAL OR CONSEQUENTIAL DAMAGES RELATING TO THE INFORMATION.</p>
<p>Copyright 1991, 1992 Bellcore. <br/> Copyright 1995-99 Andrew Lister All Rights Reserved. <br/> Copyright 1999-2002 LessTif Developers</p>
<p>The above no warranty extends to all additions and contributions. No contributor shall be held liable; this work is provided ``as is''. If this is a problem for you, then don't use this software.</p>

---
title: "wml(5)"
name: "wml"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wml/"
description: "WML – The widget meta-language file format for creating uil compilers \"widget meta-language\" \"WML\""
---

<p><b>WML</b> – The widget meta-language file format for creating uil compilers &quot;widget meta-language&quot; &quot;WML&quot;</p> <h2>DESCRIPTION</h2>
<p>The widget meta-language facility (WML) is used to generate the components of the user interface language (UIL) compiler that can change depending on the widget set. Using WML you can add support in UIL for new widgets to the Motif widget set or for a totally new widget set.</p> <h3>File</h3>
<p>WML files are ASCII files that you can modify with any standard text editor. They are accessed in the <b>tools/wml</b> directory by WML. By convention WML files have the suffix <b>.wml</b>. The Motif widget set is described in the <b>motif.wml</b> file. This is also the default WML file when using the WML facility.</p>
<p>When adding new widgets or changing widget characteristics, you should start with a copy of the <b>motif.wml</b> file. If you are creating a new widget set for use with UIL, you should start from scratch. In either case the <b>motif.wml</b> file is a good example of WML syntax, and you should familiarize yourself with it before writing your own WML file.</p>
<p>WML files have a simple syntax, similar in structure to UIL. It is made up of the following elements:</p>
<dl> 
<dt> •</dt> 
<dd>Comments</dd> 
<dt> •</dt> 
<dd>Data Type Definitions</dd> 
<dt> •</dt> 
<dd>Character Set Definitions</dd> 
<dt> •</dt> 
<dd>Enumeration Set Definitions</dd> 
<dt> •</dt> 
<dd>Control List Definitions</dd> 
<dt> •</dt> 
<dd>Class Definitions</dd> 
<dt> •</dt> 
<dd>Child Definitions</dd> 
<dt> •</dt> 
<dd>Resource Definitions</dd>
</dl>
<p>You can use space, tabs, or newlines anywhere in the syntax, as long as you do not split up keywords or strings, except that comments end at a newline. The order of elements is not important to the syntax.</p>
<p>This description uses the following additional conventions to describe the syntax of the widget meta-language:</p>
<dl> 
<dt>[  ]</dt> 
<dd>Indicates optional elements.</dd> 
<dt>...</dt> 
<dd>Indicates where an element of syntax can be repeated.</dd> 
<dt>|</dt> 
<dd>Indicates a choice among multiple items.</dd>
</dl> <h3>Comments</h3>
<p>You can include comments in the WML file. Comments have the following syntax:</p>

<pre>[any.element]!any.comment</pre>
<p>Comments begin with an exclamation point and extend to the end of the line. A comment can begin on a line by itself or follow any part of another element. A comment does not change the meaning of any other element. For example:</p>

<pre>!This is a comment
!  that spans two lines.
DataType    !This is a comment following code.</pre> <h3>Data Type Definitions</h3>
<p>Data type definitions register all the resource data types used in the file. You must register all the data types used in your WML file. Data type definitions have the following syntax:</p>

<pre>DataType
     any.datatype [{ InternalLiteral = internal.name |
          DocName = &quot;<i>string</i>&quot;; [...]}];
     [...]</pre>
<p>A data type definition begins with the keyword <b>DataType</b>. Following the <b>DataType</b> keyword is a list of data types that can be further modified with</p>
<dl> 
<dt><b>InternalLiteral</b></dt> 
<dd>This forces the value of the internal symbol table literal definition of the data type name. This modifier is only used to get around symbol table definitions hard coded into the UIL compiler. It should rarely be used.</dd> 
<dt><b>DocName</b></dt> 
<dd>This gives an arbitrary string for use in the documentation. This string is meant to supply a different name for the data type for use in the documentation, or a single name for the data type if the data type has aliases.</dd>
</dl>
<p>For example:</p>

<pre>DataType OddNumber {DocName=&quot;OddNumber&quot;;};
         NewString;</pre> <h3>Character Set Definitions</h3>
<p>Character set definitions register the Motif Toolkit name and other information for the character set names used in UIL. Character set definitions have the following syntax:</p>

<pre>CharacterSet
     any.character.set
          { [ FontListElementTag | XmStringCharsetName ] = &quot;<i>string</i>&quot;;
               [ Alias = &quot;<i>string</i>&quot; ...; |
               Direction = [ LeftToRight | RightToLeft ]; |
               ParseDirection = [ LeftToRight | RightToLeft ]; |
               CharacterSize = [ OneByte | TwoByte ]; ]
               [ ... ] };
     [ ... ]</pre>
<p>A character set definition begins with the keyword <b>CharacterSet</b>. Following the <b>CharacterSet</b> keyword is a list of character sets that can be further modified with</p>
<dl> 
<dt><b>FontListElementTag</b> | <b>XmStringCharsetName</b></dt> 
<dd>Specifies the name of the character set, which will become the character set component of a compound string segment created using this character set. This modifier is required.</dd> 
<dt><b>Alias</b></dt> 
<dd>Specifies one or more aliases for the character set name. Each alias can be used within UIL to refer to the same character set.</dd> 
<dt><b>Direction</b></dt> 
<dd>Specifies the direction of a compound string segment created using this character set. The default is <b>LeftToRight</b>.</dd> 
<dt><b>ParseDirection</b></dt> 
<dd>Specifies the direction in which an input string is parsed when a compound string segment is created using this character set. The default is whatever <b>Direction</b> is specified.</dd> 
<dt><b>CharacterSize</b></dt> 
<dd>Specifies the number of bytes in each character of a compound string segment created using this character set. The default is <b>OneByte</b>.</dd>
</dl>
<p>For example:</p>

<pre>CharacterSet
  iso_latin1
    { XmStringCharsetName = &quot;ISO8859-1&quot;;
      Alias = &quot;ISOLatin1&quot;; };
  iso_hebrew_lr
    { XmStringCharsetName = &quot;ISO8859-8&quot;;
      Alias = &quot;iso_latin8_lr&quot;;
      Direction = RightToLeft;
      ParseDirection = LeftToRight; };
  ksc_korean
    { XmStringCharsetName = &quot;KSC5601.1987-0&quot;;
      CharacterSize = TwoByte; };</pre> <h3>Enumeration Set Definitions</h3>
<p>Enumeration set definitions register the named constants used in the Motif Toolkit to specify some resource values. Enumeration set definitions have the following syntax:</p>

<pre>EnumerationSet
     resource.name: resource.type
          { enum.value.name; [ ... ] };</pre>
<p>An enumeration set definition begins with the keyword <b>EnumerationSet</b>. For each enumeration set defined, the name and type of the resource are listed. The resource name is the Motif Toolkit resource name, with the beginning <b>XmN</b> removed and with the initial letter capitalized. For example, the name of the Motif Toolkit resource <b>XmNrowColumnType</b> is <b>RowColumnType</b>. The resource type is the data type for the resource; for most resources, this is <i>integer</i>. Following the resource name and type is a list of names of enumeration values that can be used as settings for the resource. These names are the same as those in the Motif Toolkit.</p>
<p>For example:</p>

<pre>EnumerationSet
  RowColumnType: integer
    { XmWORK_AREA; XmMENU_BAR; XmMENU_POPUP;
      XmMENU_PULLDOWN; XmMENU_OPTION; };</pre>
<p>Enumeration sets also support Boolean values.</p> <h3>Control List Definitions</h3>
<p>Control list definitions assign a name to groups of controls. You can use these control lists later in class definitions to simplify the structure of your WML file. Control list definitions have the following syntax:</p>

<pre>ControlList
     any.control.list [{ any.control; [...]}];</pre>
<p>A control list definition starts with the <b>ControlList</b> keyword. Following the <b>ControlList</b> keyword are any number of control list definitions. Control list definitions are made up of a control list name followed by the set of controls it represents. For example:</p>

<pre>ControlList
        Buttons {PushButton;
                 RadioButton;
                 CascadeButton;
                 NewCascadebutton;};</pre>
<p>Each control specified in the control list must be defined as a class in the file.</p> <h3>Class Definitions</h3>
<p>Class definitions describe a particular widget class including its position in the class hierarchy, toolkit convenience function, resources, and controls. There should be one class definition for each widget or gadget in the widget set you want to support in UIL. Class definitions have the following syntax:</p>

<pre>Class class.name: MetaClass | Widget | Gadget
     [{[
     SuperClass = class.name; |
     ParentClass = parent.class.name; |
     InternalLiteral = internal.name; |
     Alias = <i>alias</i>; |
     ConvenienceFunction = convenience.function; |
     WidgetClass = widget.class; |
     DocName = &quot;<i>string</i>&quot;; |
     DialogClass = True | False; |
     Resources { any.resource.name [{
               Default = new.default.value; |
               Exclude = True |
               False;
               [...]} ];
          [...]}; |
     Controls { any.control.name; [...]};
     Children { any.child.name; [...] };
     [...]
     ]}];</pre>
<p>Class definitions start with the <b>Class</b> keyword. For each class defined, the name of the class and whether the class is a metaclass, widget, or gadget is listed. Each class definition can be further modified with the keywords described in the following list.</p>
<dl> 
<dt><b>SuperClass</b></dt> 
<dd>This indicates the name of the parent class. Only the root of the hierarchy does not specify a SuperClass.</dd> 
<dt><b>ParentClass</b></dt> 
<dd>This indicates the name of the widget's automatically created parent class if one exists. This allows resources for that automatically created class to be used in instances of this class. For example, <b>XmBulletinBoardDialog</b> creates both an <b>XmBulletinBoard</b> and an <b>XmDialogShell</b>. To access the resources of the <b>XmDialogShell</b> parent class it must be specified here.</dd> 
<dt><b>InternalLiteral</b></dt> 
<dd>This forces the value of the internal symbol table literal definition of the class name. This modifier is only used to get around symbol table definitions hard coded into the UIL compiler. It should rarely be used.</dd> 
<dt><b>Alias</b></dt> 
<dd>This indicates alternate names for the class for use in a UIL specification.</dd> 
<dt><b>ConvenienceFunction</b></dt> 
<dd>This indicates the name of the creation convenience function for this class. All widget and gadget classes must have a <b>ConvenienceFunction.</b></dd> 
<dt><b>WidgetClass</b></dt> 
<dd>This indicates the associated widget class of gadget type classes. Presently, nothing is done with this value.</dd> 
<dt><b>DocName</b></dt> 
<dd>This defines an arbitrary string for use in the documentation. Presently, nothing is done with this value.</dd> 
<dt><b>DialogClass</b></dt> 
<dd>This indicates whether the class is a dialog class. Presently, nothing is done with this value.</dd> 
<dt><b>Resources</b></dt> 
<dd>This lists the resources of the widget class. This keyword can be further modified with</dd>
</dl> <dl> 
<dt><b>Default</b></dt> 
<dd>This specifies a new default value for this resource. Resource default values are usually set in the resource definition. If an inherited resource's default value is changed by the class, the new default value should be noted here.</dd> 
<dt><b>Exclude</b></dt> 
<dd>This specifies whether an inherited resource should be excluded from the resource list of the class. <b>Exclude</b> is False by default.</dd>
</dl> <dl> 
<dt><b>Children</b></dt> 
<dd>This lists the names of the automatically created children of this class, so that those children can be accessed in the UIL file.</dd> 
<dt><b>Controls</b></dt> 
<dd>This lists the controls that the widget class allows. The controls can be other classes or a control list from the control list definition.</dd>
</dl>
<p>The following example uses the examples from the data type definitions and control list definitions above.</p>

<pre>Class
     TopLevelWidget: MetaClass
          {
          Resources
               {
               XtbNfirstResource;
               XtbNsecondResource;
               };
          };
     NewWidget: Widget
          {
          SuperClass = TopLevelWidget;
          ConvenienceFunction =
              XtbCreateNewWidget;
          Resources
               {
               XtbNnewResource;
               XtbNfirstResource
                  {Default=&quot;XtbNEW_VALUE&quot;;};
               XtbNsecondResource
                  {Exclude=True;};
               };
          Controls
               {
               NewWidget;
               Buttons;
               };
          };</pre> <h3>Child Definitions</h3>
<p>Child definitions register the classes of automatically created children. Automatically created children are referenced elsewhere in a <b>uil</b> file using the <b>Children</b> keyword within a class definition. Child definitions have the following syntax:</p>
<p><b>Child</b> <b>child.name</b> <b>:</b> <b>class.name</b><b>;</b> [...]</p>
<p>Where <b>child.name</b> is the name of the automatically created child and <b>class.name</b> is the name of the class of that child.</p> <h3>Resource Definitions</h3>
<p>Resource definitions describe a particular resource including its type, and default value. There should be a resource definition for each new resource referenced in the class definitions. Resource definitions have the following syntax:</p>

<pre>Resource
     resource.name: Argument | Reason | Constraint | SubResource
          [{[
          Type = <i>type</i>;
          [ResourceLiteral = resource.literal; ]
          [InternalLiteral = internal.name; ]
          [Alias = <i>alias</i>; ]
          [Related = <i>related</i>; ]
          [Default = <i>default</i>; ]
          [DocName = doc.name; ]
          [...]}]
     [...]</pre>
<p>Resource definitions start with the <b>Resource</b> keyword. For each resource definition, the name of the resource and whether the resource is an argument, reason, constraint or subresource is listed.</p>
<dl> 
<dt><b>Argument</b></dt> 
<dd>Indicates a standard resource</dd> 
<dt><b>Reason</b></dt> 
<dd>Indicates a callback resource</dd> 
<dt><b>Constraint</b></dt> 
<dd>Indicates a constraint resource</dd> 
<dt><b>SubResource</b></dt> 
<dd>Presently, nothing is done with this value</dd>
</dl>
<p>The resource definition can be further modified with the following keywords:</p>
<dl> 
<dt><b>Type</b></dt> 
<dd>This indicates the data type of the resource. It must be listed in the data type definition.</dd> 
<dt><b>ResourceLiteral</b></dt> 
<dd>This indicates the keyword used in the UIL file to reference the resource. In Motif, the resource name is the same as the <b>ResourceLiteral</b>.</dd> 
<dt><b>InternalLiteral</b></dt> 
<dd>This forces the value of the internal symbol table literal definition of the resource name. This modifier is only used to get around symbol table definitions hard coded into the UIL compiler. It should rarely be used.</dd> 
<dt><b>Alias</b></dt> 
<dd>This indicates alternate names for the resource for use in a UIL specification.</dd> 
<dt><b>Related</b></dt> 
<dd>This is a special purpose field that allows resources that act as a counter for the current resources to be related to the resource. UIL automatically sets the value of this related resource to the number of items in the compiled instance of type <b>resource.name</b>.</dd> 
<dt><b>Default</b></dt> 
<dd>This indicates the default value of the resource.</dd> 
<dt><b>DocName</b></dt> 
<dd>This defines an arbitrary string for use in the documentation. Presently, nothing is done with this value.</dd>
</dl>
<p>The following example uses the examples from the data type definitions, control list definitions and class definitions above.</p>

<pre>Resource
     XtbNfirstResource: Argument
          { Type = OddNumber;
            Default = &quot;XtbOLD_VALUE&quot;;};
     XtbNsecondResource: Argument
          { Type = NewString;
            Default = &quot;XtbNEW_STRING&quot;; };
     XtbNnewResource: Argument
          { Type = OddNumber;
            Default = &quot;XtbODD_NUMBER&quot;; };</pre>

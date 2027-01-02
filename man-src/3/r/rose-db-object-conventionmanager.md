---
title: "Rose::DB::Object::ConventionManager(3)"
name: "rose-db-object-conventionmanager"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-conventionmanager/"
description: "Rose::DB::Object::ConventionManager – Provide missing metadata by convention."
---

<p>Rose::DB::Object::ConventionManager – Provide missing metadata by convention.</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Product;
  use base 'Rose::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup(columns =&gt; [ ... ]);
  # No table is set above, but look at this: the
  # convention manager provided one for us.
  print __PACKAGE__-&gt;meta-&gt;table; # "products"
  ##
  ## See the EXAMPLE section below for a more complete demonstration.
  ##</code></pre><h2>DESCRIPTION</h2>
<p>Each Rose::DB::Object-derived object has a convention manager that it uses to fill in missing metadata. The convention manager encapsulates a set of rules (conventions) for generating various pieces of metadata in the absence of explicitly specified values: table names, column names, etc.</p>
<p>Each Rose::DB::Object-derived class's convention manager object is stored in the convention_manager attribute of its Rose::DB::Object::Metadata (meta) object. Rose::DB::Object::ConventionManager is the default convention manager class.</p>
<p>The object method documentation below describes both the purpose of each convention manager method and the particular rules that Rose::DB::Object::ConventionManager follows to fulfill that purpose. Subclasses must honor the purpose of each method, but are free to use any rules they choose.</p>
<p><b>Note well:</b> When reading the descriptions of the rules used by each convention manager method below, remember that only values that are <i>missing</i> will be set by the convention manager. Explicitly providing a value for a piece of metadata obviates the need for the convention manager to generate one.</p>
<p>If insufficient information is available, or if the convention manager simply declines to fulfill a request, undef may be returned from any metadata-generating method.</p>
<p>In the documentation, the adjectives &quot;local&quot; and &quot;foreign&quot; are used to distinguish between the things that belong to the convention manager's class and the class on &quot;the other side&quot; of the inter-table relationship, respectively.</p> <h2>SUMMARY OF DEFAULT CONVENTIONS</h2>
<p>Although the object method documentation below includes all the information required to understand the default conventions, it's also quite spread out. What follows is a summary of the default conventions. Some details have necessarily been omitted or simplified for the sake of brevity, but this summary should give you a good starting point for further exploration.</p>
<p>Here's a brief summary of the default conventions as implemented in Rose::DB::Object::ConventionManager.</p>
<dl> 
<dt><b>Table, column, foreign key, and relationship names are lowercase, with underscores separating words.</b></dt> 
<dd>Examples: &quot;products&quot;, &quot;street_address&quot;, &quot;date_created&quot;, &quot;vendor_id&quot;.</dd> 
<dt><b>Table names are plural.</b></dt> 
<dd>Examples: &quot;products&quot;, &quot;vendors&quot;, &quot;codes&quot;, &quot;customer_details&quot;, &quot;employee_addresses&quot;. <p>(This convention can be overridden via the tables_are_singular method.)</p> </dd> 
<dt><b>Class names are singular, title-cased, with nothing separating words.</b></dt> 
<dd>Examples: &quot;Product&quot;, &quot;Vendor&quot;, &quot;Code&quot;, &quot;CustomerDetail&quot;, &quot;EmployeeAddress&quot;.</dd> 
<dt><b>Primary key column names do not contain the table name.</b></dt> 
<dd>For example, the primary key column name in the &quot;products&quot; table might be &quot;id&quot; or &quot;sku&quot;, but should <b>not</b> be &quot;product_id&quot; or &quot;product_sku&quot;.</dd> 
<dt><b>Foreign key column names are made from the singular version of the foreign table's name joined (with an underscore) to the foreign table's key column name.</b></dt> 
<dd>Examples: &quot;product_sku&quot;, &quot;vendor_id&quot;, &quot;employee_address_id&quot;.</dd> 
<dt><b>One-to-one and many-to-one relationship names are singular.</b></dt> 
<dd>Examples: &quot;product&quot;, &quot;vendor&quot;, &quot;code&quot;. These relationships may point to zero or one foreign object. The default method names generated from such relationships are based on the relationship names, so singular names make the most sense.</dd> 
<dt><b>One-to-many and many-to-many relationship names are plural.</b></dt> 
<dd>Examples: &quot;colors&quot;, &quot;prices&quot;, &quot;customer_details&quot;. These relationships may point to more than one foreign object. The default method names generated from such relationships are based on the relationship names, so plural names make the most sense.</dd> 
<dt><b>Mapping tables and their associated classes that participate in many-to-many relationships are named according a formula that combines the names of the two classes/tables that are being linked.</b></dt> 
<dd>See the auto_relationship, looks_like_map_class, and looks_like_map_table documentation for all the details.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Constructs a new object based on PARAMS, where PARAMS are name/value pairs. Any object attribute is a valid parameter name.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>auto_column_method_name TYPE, COLUMN, NAME, OBJECT_CLASS</b></dt> 
<dd>Given a Rose::DB::Object::Metadata::Column column type, a Rose::DB::Object::Metadata::Column object or column name, a default method name, and a Rose::DB::Object-derived class name, return an appropriate method name. The default implementation simply returns undef, relying on the hard-coded default method-type-to-name mapping implemented in Rose::DB::Object::Metadata's method_name_from_column method.</dd> 
<dt><b>auto_foreign_key NAME [, SPEC]</b></dt> 
<dd>Given a foreign key name and an optional reference to a hash SPEC of the type passed to Rose::DB::Object::Metadata's add_foreign_keys method, return an appropriately constructed Rose::DB::Object::Metadata::ForeignKey object. <p>The foreign key's class name is generated by calling related_table_to_class, passing NAME and the convention manager's class as arguments. An attempt is made is load the class. If this fails, the foreign key's class name is not set.</p> <p>The foreign key's key_columns are only set if both the &quot;local&quot; and &quot;foreign&quot; tables have single-column primary keys. The foreign class's primary key column name is used as the foreign column in the key_columns map. If there is a local column with the same name as the foreign key name, and if that column is aliased (making way for the foreign key method to use that name), then that is used as the local column. If not, then the local column name is generated by joining the foreign key name and the foreign class's primary key column name with an underscore. If no column by that name exists, then the search is abandoned. Example:</p> <p>Given these pieces:</p>  <pre>    Name        Description                        Value
    ---------   --------------------------------   -------
    NAME        Foreign key name                   vendor
    FCLASS      Foreign class                      My::Vendor
    FPK         Foreign primary key column name    id
    </pre> <p>Consider column maps in this order:</p>  <pre>    Value                   Formula                         
    ---------------------   ----------------------
    { vendor =&gt; 'id' }      { NAME =&gt; FPK }
    { vendor_id =&gt; 'id' }   { &lt;NAME&gt;_&lt;FPK&gt; =&gt; FPK }
    </pre> </dd> 
<dt><b>auto_foreign_key_name FOREIGN_CLASS, CURRENT_NAME, KEY_COLUMNS, USED_NAMES</b></dt> 
<dd>Given the name of a foreign class, the current foreign key name (if any), a reference to a hash of key columns, and a reference to a hash whose keys are foreign key names already used in this class, return a name for the foreign key. <p>If there is more than one pair of columns in KEY_COLUMNS, then the name is generated by calling plural_to_singular, passing the table name of the foreign class. The CURRENT_NAME is used if the call to plural_to_singular does not return a true value.</p> <p>If there is just one pair of columns in KEY_COLUMNS, and if the name of the local column ends with an underscore and the name of the referenced column, then that part of the column name is removed and the remaining string is used as the foreign key name. For example, given the following tables:</p>  <pre>    CREATE TABLE categories
    (
      id  SERIAL PRIMARY KEY,
      ...
    );
    CREATE TABLE products
    (
      category_id  INT REFERENCES categories (id),
      ...
    );
    </pre> <p>The foreign key name would be &quot;category&quot;, which is the name of the referring column (&quot;category_id&quot;) with an underscore and the name of the referenced column (&quot;_id&quot;) removed from the end of it.</p> <p>If the foreign key has only one column, but it does not meet the criteria described above, then the name is generated by calling plural_to_singular, passing the table name of the foreign class. The CURRENT_NAME is used if the call to plural_to_singular does not return a true value.</p> <p>If the name selected using the above techniques is in the USED_NAMES hash, or is the same as that of an existing or potential method in the target class, then the suffixes &quot;_obj&quot; and &quot;_object&quot; are tried in that order. If neither of those suffixes resolves the situation, then ascending numeric suffixes starting with &quot;1&quot; are tried until a unique name is found.</p> </dd> 
<dt><b>auto_manager_base_name TABLE, CLASS</b></dt> 
<dd>Given a table name and the name of the Rose::DB::Object-derived class that fronts it, return a base name suitable for use as the value of the &quot;base_name&quot; parameter to Rose::DB::Object::Manager's make_manager_methods method. <p>If no table is specified then the table name is derived from the current class name by calling class_to_table_plural.</p> <p>If tables_are_singular is true, then TABLE is passed to the singular_to_plural method and the result is returned. Otherwise, TABLE is returned as-is.</p> </dd> 
<dt><b>auto_manager_base_class</b></dt> 
<dd>Return the class that all manager classes will default to inheriting from. By default this will be Rose::DB::Object::Manager.</dd> 
<dt><b>auto_manager_class_name CLASS</b></dt> 
<dd>Given the name of a Rose::DB::Object-derived class, returns a class name for a Rose::DB::Object::Manager-derived class to manage such objects. The default implementation simply appends &quot;::Manager&quot; to the Rose::DB::Object-derived class name.</dd> 
<dt><b>auto_manager_method_name TYPE, BASE_NAME, OBJECT_CLASS</b></dt> 
<dd>Given the specified Rose::DB::Object::Manager method type, base name, and object class return an appropriate manager method name. The default implementation simply returns undef, relying on the hard-coded default method-type-to-name mapping implemented in Rose::DB::Object::Manager's make_manager_methods method.</dd> 
<dt><b>auto_relationship_name_many_to_many FK, MAPCLASS</b></dt> 
<dd>Return the name of a &quot;many to many&quot; relationship that fetches objects from the table pointed to by the Rose::DB::Object::Metadata::ForeignKey object FK by going through the class MAPCLASS. <p>The default implementation passes the name of the table pointed to by FK through the singular_to_plural method in order to build the name.</p> <p>If the selected name is the name of an existing or potential method in the target class, then the suffixes &quot;_objs&quot; and &quot;_objects&quot; are tried in that order. If neither of those suffixes resolves the situation, then ascending numeric suffixes starting with &quot;1&quot; are tried until a unique name is found.</p> </dd> 
<dt><b>auto_relationship_name_one_to_many TABLE, CLASS</b></dt> 
<dd>Return the name of a &quot;one to many&quot; relationship that fetches objects from the specified TABLE and CLASS. <p>If tables_are_singular is true, then TABLE is passed to the singular_to_plural method and the result is used as the name. Otherwise, TABLE is used as-is.</p> <p>If the selected name is the name of an existing or potential method in the target class, then the suffixes &quot;_objs&quot; and &quot;_objects&quot; are tried in that order. If neither of those suffixes resolves the situation, then ascending numeric suffixes starting with &quot;1&quot; are tried until a unique name is found.</p> </dd> 
<dt><b>auto_relationship_name_one_to_one TABLE, CLASS</b></dt> 
<dd>Return the name of a &quot;one to one&quot; relationship that fetches an object from the specified TABLE and CLASS. The default implementation returns a singular version of the table name. <p>If the selected name is the name of an existing or potential method in the target class, then the suffixes &quot;obj_&quot; and &quot;_object&quot; are tried in that order. If neither of those suffixes resolves the situation, then ascending numeric suffixes starting with &quot;1&quot; are tried until a unique name is found.</p> </dd> 
<dt><b>auto_primary_key_column_names</b></dt> 
<dd>Returns a reference to an array of primary key column names. <p>If a column named &quot;id&quot; exists, it is selected as the sole primary key column name. If not, the column name generated by joining the return value of class_to_table_singular with &quot;_id&quot; is considered. If no column with that name exists, then the first column (sorted alphabetically) whose type is &quot;serial&quot; is selected. If all of the above fails, then the first column is selected as the primary key column (assuming one exists).</p> <p>Examples:</p>  <pre>    My::A-&gt;meta-&gt;columns(qw(a a_id id));
    print My::A-&gt;meta-&gt;primary_key_columns; # &quot;id&quot;
    My::B-&gt;meta-&gt;columns(qw(b b_id foo));
    print My::B-&gt;meta-&gt;primary_key_columns; # &quot;a_id&quot;
    My::D-&gt;meta-&gt;columns
    (
      cnt  =&gt; { type =&gt; 'int' }, 
      dub  =&gt; { type =&gt; 'serial' }, 
      foo  =&gt; { type =&gt; 'serial'},
      a_id =&gt; { type =&gt; 'int' }
    )
    print My::D-&gt;meta-&gt;primary_key_columns; # &quot;dub&quot;
    My::C-&gt;meta-&gt;columns(qw(foo bar baz));
    print My::C-&gt;meta-&gt;primary_key_columns; # &quot;foo&quot;
    </pre> </dd> 
<dt><b>auto_relationship NAME, RELATIONSHIP_CLASS [, SPEC]</b></dt> 
<dd>Given a relationship name, a Rose::DB::Object::Metadata::Relationship-derived class name, and an optional reference to a hash SPEC of the type passed to Rose::DB::Object::Metadata's add_relationships method, return an appropriately constructed Rose::DB::Object::Metadata::Relationship-derived object. <p>If the relationship's type is &quot;one to one&quot; or &quot;many to one&quot;, then the relationship's class name is generated by calling related_table_to_class, passing NAME and the convention manager's class as arguments. An attempt is made is load the class. If this fails, the relationship's class name is not set.</p> <p>The column map for &quot;one to one&quot; and &quot;many to one&quot; relationships is generated using the same rules used to generate key_columns in the auto_foreign_key method.</p> <p>If the relationship's type is &quot;one to many&quot; then the relationship's class name is generated by calling plural_to_singular on NAME, then passing that value along with the convention manager's class to the related_table_to_class method. An attempt is made is load the class. If this fails, the relationship's class name is not set.</p> <p>The column map for a &quot;one to many&quot; relationship is only set if both the &quot;local&quot; and &quot;foreign&quot; tables have single-column primary keys. The following ordered list of combinations is considered.</p> <p>Given:</p>  <pre>   Local class:   My::Product
   Foreign class: My::Price
   Relationship:  prices
    </pre> <p>Generate these pieces:</p>  <pre>    Name        Description                         Value
    ---------   ---------------------------------   -------
    LTABLE_S    Local class_to_table_singular()     product
    LPK         Local primary key column name       id
    FPK         Foreign primary key column name     id
    </pre> <p>Consider column maps in this order:</p>  <pre>    Value                     Formula                         
    ----------------------    --------------------------
    { id =&gt; 'product' }       { LPK =&gt; LTABLE_S }
    { id =&gt; 'product_id' }    { LPK =&gt; &lt;LTABLE_S&gt;_&lt;PK&gt; }
    </pre> <p>The first value whose foreign column actually exists in the foreign table is chosen.</p> <p>If the relationship's type is &quot;many to many&quot; then the relationship's map_class is chosen from a list of possibilities. This list is generated by constructing singular and plural versions of the local and foreign class names (sans prefixes) and then joining them in various ways, all re-prefixed by the class prefix of the convention manager's class. Example:</p> <p>Given:</p>  <pre>   Local class:   My::Product
   Foreign class: My::Color
   Relationship:  colors
    </pre> <p>Generate these pieces:</p>  <pre>    Name        Description                         Value
    ---------   ---------------------------------   -------
    PREFIX      Local class prefix                  My::
    LCLASS_S    Unprefixed local class, singular    Product
    LCLASS_P    Unprefixed local class, plural      Products
    FCLASS_S    Unprefixed foreign class, singular  Color
    FCLASS_P    Unprefixed foreign class, plural    Colors
    </pre> <p>Consider map class names in this order:</p>  <pre>    Value                   Formula                         
    ---------------         ---------------------           
    My::ProductsColorsMap   &lt;PREFIX&gt;&lt;LCLASS_P&gt;&lt;FCLASS_P&gt;Map 
    My::ProductColorMap     &lt;PREFIX&gt;&lt;LCLASS_S&gt;&lt;FCLASS_S&gt;Map 
    My::ColorsProductsMap   &lt;PREFIX&gt;&lt;FCLASS_P&gt;&lt;LCLASS_P&gt;Map 
    My::ColorProductMap     &lt;PREFIX&gt;&lt;FCLASS_S&gt;&lt;LCLASS_S&gt;Map 
    My::ProductsColors      &lt;PREFIX&gt;&lt;LCLASS_P&gt;&lt;FCLASS_P&gt;
    My::ProductColors       &lt;PREFIX&gt;&lt;LCLASS_S&gt;&lt;FCLASS_P&gt;
    My::ColorsProducts      &lt;PREFIX&gt;&lt;FCLASS_P&gt;&lt;LCLASS_P&gt;
    My::ColorProducts       &lt;PREFIX&gt;&lt;FCLASS_S&gt;&lt;LCLASS_P&gt;
    My::ColorMap            &lt;PREFIX&gt;&lt;FCLASS_S&gt;Map 
    My::ColorsMap           &lt;PREFIX&gt;&lt;FCLASS_P&gt;Map 
    My::ProductMap          &lt;PREFIX&gt;&lt;LCLASS_S&gt;Map 
    My::ProductsMap         &lt;PREFIX&gt;&lt;LCLASS_P&gt;Map
    </pre> <p>The first class found that inherits from Rose::DB::Object and is loaded successfully will be chosen as the relationship's map_class.</p> </dd> 
<dt><b>auto_table_name</b></dt> 
<dd>Returns a table name for the convention manager's class. <p>Class names are singular and table names are plural. To build the table name, the class prefix is removed from the class name, transitions from lowercase letters or digits to uppercase letters have underscores inserted, and the whole thing is converted to lowercase.</p> <p>Examples:</p>  <pre>    Class         Table
    -----------   --------
    Product       products
    My::Product   products
    My::BigBox    big_boxes
    My5HatPig     my5_hat_pig
    </pre> </dd> 
<dt><b>class [CLASS]</b></dt> 
<dd>Get or set the Rose::DB::Object-derived class that this convention manager belongs to.</dd> 
<dt><b>class_prefix CLASS</b></dt> 
<dd>Given a class name, return the prefix, if any, before the last component of the namespace, including the final &quot;::&quot;. If there is no prefix, an empty string is returned. <p>Examples:</p>  <pre>    Class         Prefix
    -----------   --------------
    Product       &lt;empty string&gt;
    My::Product   My::
    A::B::C::D    A::B::C::
    </pre> </dd> 
<dt><b>class_to_table_plural [CLASS]</b></dt> 
<dd>Given a class name, or the convention manager's class if omitted, return a plural version of the corresponding table name. <p>To do this, the output of the class_to_table_singular method is passed to a call to the singular_to_plural method. (The CLASS argument, if any, is passed to the call to class_to_table_singular.)</p> <p>Examples:</p>  <pre>    Class         Table
    -----------   --------
    Product       products
    My::Product   products
    My::Box       boxes
    </pre> </dd> 
<dt><b>class_to_table_singular [CLASS]</b></dt> 
<dd>Given a class name, or the convention manager's class if omitted, return a singular version of the corresponding table name. <p>Examples:</p>  <pre>    Class         Table
    -----------   --------
    Product       product
    My::Product   product
    My::Box       box
    </pre> </dd> 
<dt><b>force_lowercase [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not metadata entity names should be forced to lowercase even when the related entity is uppercase or mixed case. (&quot;Metadata entities&quot; are thing like columns, relationships, and foreign keys.) The default value is false.</dd> 
<dt><b>is_map_class CLASS</b></dt> 
<dd>Returns true if CLASS is a map class used as part of a many to many relationship, false if it does not. <p>The default implementations returns true if CLASS is derived from Rose::DB::Object and its table name looks like a map table name according to the looks_like_map_table method and the looks_like_map_class method returns either true or undef.</p> <p>Override this method to control which classes are considered map classes. Note that it may be called several times on the same class at various stages of that class's construction.</p> </dd> 
<dt><b>looks_like_map_class CLASS</b></dt> 
<dd>Given the class name CLASS, returns true if it looks like the name of a map class used as part of a many to many relationship, false (but defined) if it does not, and undef if it's unsure. <p>The default implementation returns true if CLASS is derived from Rose::DB::Object and has exactly two foreign keys. It returns false (but defined) if CLASS is derived from Rose::DB::Object and has been initialized (or if the foreign keys have been auto-initialized) and the CLASS has no deferred foreign keys. It returns undef otherwise.</p> </dd> 
<dt><b>looks_like_map_table TABLE</b></dt> 
<dd>Returns true if TABLE looks like the name of a mapping table used as part of a many to many relationship, false (but defined) if it does not, and undef if it's unsure. <p>The default implementation returns true if TABLE is in one of these forms:</p>  <pre>    Regex                     Examples
    -----------------------   -----------------------------
    (\w+_){2,}map             pig_toe_map, pig_skin_toe_map
    (\w+_)*\w+_(\w+_)*\w+s    pig_toes, pig_skin_toe_jams
    (\w+_)*\w+s_(\w+_)*\w+s   pigs_toes, pig_skins_toe_jams
    </pre> <p>It returns false otherwise.</p> </dd> 
<dt><b>meta [META]</b></dt> 
<dd>Get or set the Rose::DB::Object::Metadata object associated with the class that this convention manager belongs to.</dd> 
<dt><b>plural_to_singular STRING</b></dt> 
<dd>Returns the singular version of STRING. If a plural_to_singular_function is defined, then this method simply passes STRING to that function. <p>Otherwise, the following rules are applied, case-insensitively.</p> <p>* If STRING ends in &quot;ies&quot;, then the &quot;ies&quot; is replaced with &quot;y&quot;.</p> <p>* If STRING ends in &quot;ses&quot; then the &quot;ses&quot; is replaced with &quot;s&quot;.</p> <p>* If STRING matches &quot;/[aeiouy]ss$/i&quot;, it is returned unmodified.</p> <p>For all other cases, the letter &quot;s&quot; is removed from the end of STRING and the result is returned.</p> </dd> 
<dt><b>plural_to_singular_function [CODEREF]</b></dt> 
<dd>Get or set a reference to the function used to convert strings to singular. The function should take a single string as an argument and return a singular version of the string. This function is undefined by default.</dd> 
<dt><b>related_table_to_class TABLE, LOCAL_CLASS</b></dt> 
<dd>Given a table name and a local class name, return the name of the related class that fronts the table. <p>To do this, table_to_class is called with TABLE and the class_prefix of LOCAL_CLASS passed as arguments.</p> <p>Examples:</p>  <pre>    Table         Local Class     Related Class
    -----------   ------------    ----------------
    prices        My::Product     My::Price
    big_hats      A::B::FooBar    A::B::BigHat
    a1_steaks     Meat            A1Steak
    </pre> </dd> 
<dt><b>singular_to_plural STRING</b></dt> 
<dd>Returns the plural version of STRING. If a singular_to_plural_function is defined, then this method simply passes STRING to that function. Otherwise, the following rules are applied, case-insensitively, to form the plural. <p>* If STRING ends in &quot;x&quot;, &quot;ss&quot;, or &quot;es&quot;, then &quot;es&quot; is appended.</p> <p>* If STRING ends in &quot;y&quot; then the &quot;y&quot; is replaced with &quot;ies&quot;.</p> <p>* If STRING ends in &quot;s&quot; then it is returned as-is.</p> <p>* Otherwise, &quot;s&quot; is appended.</p> </dd> 
<dt><b>singular_to_plural_function [CODEREF]</b></dt> 
<dd>Get or set a reference to the function used to convert strings to plural. The function should take a single string as an argument and return a plural version of the string. This function is undefined by default.</dd> 
<dt><b>table_singular</b></dt> 
<dd>Let TABLE be the return value of the table method called on the meta attribute of this object. <p>If tables_are_singular is true, then TABLE is returned as-is. Otherwise, TABLE is passed to the plural_to_singular method and the result is returned. Otherwise, TABLE is returned as-is.</p> </dd> 
<dt><b>table_plural</b></dt> 
<dd>Let TABLE be the return value of the table method called on the meta attribute of this object. <p>If tables_are_singular is true, then TABLE is passed to the singular_to_plural method and the result is returned. Otherwise, TABLE is returned as-is.</p> </dd> 
<dt><b>table_to_class TABLE [, PREFIX]</b></dt> 
<dd>Given a table name and an optional class prefix, return the corresponding class name. The prefix will be appended to the class name, if present. The prefix should end in &quot;::&quot;. <p>To do this, any letter that follows an underscore (&quot;_&quot;) in the table name is replaced with an uppercase version of itself, and the underscore is removed.</p> <p>Examples:</p>  <pre>    Table         Prefix   Class
    -----------   ------   -----------
    products      My::     My::Product
    products      &lt;none&gt;   Product
    big_hats      My::     My::BigHat
    my5_hat_pig   &lt;none&gt;   My5HatPig
    </pre> </dd> 
<dt><b>tables_are_singular [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not table names are expected to be singular. The default value is false, meaning that table names are expected to be plural.</dd>
</dl> <h2>PROTECTED API</h2>
<p>These methods are not part of the public interface, but are supported for use by subclasses. Put another way, given an unknown object that &quot;isa&quot; Rose::DB::Object::Metadata::ConventionManager, there should be no expectation that the following methods exist. But subclasses, which know the exact class from which they inherit, are free to use these methods in order to implement the public API described above.</p>
<dl> 
<dt><b>init_plural_to_singular_function</b></dt> 
<dd>Override this method and return a reference to a function that takes a single string as an argument and returns a singular version of that string.</dd> 
<dt><b>init_singular_to_plural_function</b></dt> 
<dd>Override this method and return a reference to a function that takes a single string as an argument and returns a plural version of that string.</dd>
</dl> <h2>TIPS AND TRICKS</h2>
<p>Much of the richness of a convention manager relies upon the quality of the singular_to_plural and plural_to_singular methods. The default implementations are primitive at best. For example, singular_to_plural will not correctly form the plural of the word &quot;alumnus&quot;.</p>
<p>One easy way to improve this is by setting a custom singular_to_plural_function. Here's an example using the handy Lingua::EN::Inflect module:</p>

<pre>    package My::Product;
    ...
    use Lingua::EN::Inflect;
    $cm = __PACKAGE__-&gt;meta-&gt;convention_manager;
    $cm-&gt;singular_to_plural_function(\&amp;Lingua::EN::Inflect::PL);
    print $cm-&gt;singular_to_plural('person'); # &quot;people&quot;
</pre>
<p>But that's a bit of a pain to do in every single class. An easier way to do it for all of your classes is to make a new Rose::DB::Object::Metadata subclass that overrides the init_convention_manager method, then make a Rose::DB::Object-derived base class that uses your new metadata class. Example:</p>

<pre>    package My::DB::Metadata;
    use Rose::DB::Object::Metadata;
    our @ISA = qw(Rose::DB::Object::Metadata);
    use Lingua::EN::Inflect;
    sub init_convention_manager
    {
      my $self = shift;
      # Let the base class make ths convention manager object
      my $cm = $self-&gt;SUPER::init_convention_manager(@_);
      # Set the new singular-to-plural function
      $cm-&gt;singular_to_plural_function(\&amp;Lingua::EN::Inflect::PL);
      # Return the modified convention manager
      return $cm;
    }
    ...
    package My::DB::Object;
    use My::DB::Metadata;
    use Rose::DB::Object;
    our @ISA = qw(Rose::DB::Object); 
    sub meta_class { 'My::DB::Metadata' }
    ...
    package My::Person;
    use My::DB::Object;
    our @ISA = qw(My::DB::Object); 
    # The big pay-off: smart plurals!
    print __PACKAGE__-&gt;meta-&gt;table; # &quot;people&quot;
</pre>
<p>You might wonder why I don't use Lingua::EN::Inflect in Rose::DB::Object::ConventionManager to save you this effort. The answer is that the Lingua::EN::Inflect module adds almost a megabyte of memory overhead on my system. I'd rather not incur that overhead just for the sake of being more clever about naming conventions. Furthermore, as primitive as the default plural-forming is, at least it's deterministic. Guessing what Lingua::EN::Inflect will return is not always easy, and the results can change depending on which version Lingua::EN::Inflect you have installed.</p> <h2>EXAMPLE</h2>
<p>Here's a complete example of nearly all of the major features of Rose::DB::Object::ConventionManager. Let's start with the database schema. (This example uses PostgreSQL, but any supported database with native foreign key support will work.)</p>

<pre>  CREATE TABLE vendors
  (
    id    SERIAL NOT NULL PRIMARY KEY,
    name  VARCHAR(255)
  );
  CREATE TABLE colors
  (
    code  CHAR(3) NOT NULL PRIMARY KEY,
    name  VARCHAR(255)
  );
  CREATE TABLE products
  (
    id        SERIAL NOT NULL PRIMARY KEY,
    name      VARCHAR(255),
    vendor_id INT NOT NULL REFERENCES vendors (id)
  );
  CREATE TABLE prices
  (
    price_id    SERIAL NOT NULL PRIMARY KEY,
    product_id  INT NOT NULL REFERENCES products (id),
    region      CHAR(2) NOT NULL DEFAULT 'US',
    price       DECIMAL(10,2) NOT NULL
  );
  CREATE TABLE product_colors
  (
    id           SERIAL NOT NULL PRIMARY KEY,
    product_id   INT NOT NULL REFERENCES products (id),
    color_code   CHAR(3) NOT NULL REFERENCES colors (code)
  );
</pre>
<p>Now the classes:</p>

<pre>  # Rose::DB subclass to handle the db connection
  package My::DB;
  use base 'Rose::DB';
  My::DB-&gt;register_db
  (
    type     =&gt; 'default',
    domain   =&gt; 'default',
    driver   =&gt; 'Pg',
    database =&gt; 'test',
    username =&gt; 'postgres',
  );
  ...
  # Common Rose::DB::Object-derived base class for the other objects
  package My::Object;
  use My::DB;
  use base 'Rose::DB::Object';
  sub init_db { My::DB-&gt;new }
  ...
  package My::Price;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    columns =&gt;
    [
      price_id   =&gt; { type =&gt; 'serial', not_null =&gt; 1 },
      product_id =&gt; { type =&gt; 'int' },
      region     =&gt; { type =&gt; 'char', length =&gt; 2, default =&gt; 'US' },
      price      =&gt; { type =&gt; 'decimal', precision =&gt; 10, scale =&gt; 2 },
    ],
    foreign_keys =&gt; [ 'product' ],
  );
  ...
  package My::Vendor;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    columns =&gt;
    [
      id    =&gt; { type =&gt; 'serial', not_null =&gt; 1 },
      name  =&gt; { type =&gt; 'varchar', length =&gt; 255 },
    ],
  );
  ...
  package My::Color;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    columns =&gt;
    [
      code =&gt; { type =&gt; 'char', length =&gt; 3, not_null =&gt; 1 },
      name =&gt; { type =&gt; 'varchar', length =&gt; 255 },
    ],
  );
  ...
  package My::Product;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    columns =&gt;
    [
      id        =&gt; { type =&gt; 'serial', not_null =&gt; 1 },
      name      =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      vendor_id =&gt; { type =&gt; 'int' },
    ],
    foreign_keys =&gt; [ 'vendor' ],
    relationships =&gt;
    [
      prices =&gt; { type =&gt; 'one to many' },
      colors =&gt; { type =&gt; 'many to many' },
    ],
  );
  ...
  package My::ProductColors;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    columns      =&gt; [ qw(id product_id color_code) ],
    foreign_keys =&gt; [ 'product', 'color' ],
  );
</pre>
<p>Let's add some data:</p>

<pre>  INSERT INTO vendors (id, name) VALUES (1, 'V1');
  INSERT INTO vendors (id, name) VALUES (2, 'V2');
  INSERT INTO products (id, name, vendor_id) VALUES (1, 'A', 1);
  INSERT INTO products (id, name, vendor_id) VALUES (2, 'B', 2);
  INSERT INTO products (id, name, vendor_id) VALUES (3, 'C', 1);
  INSERT INTO prices (product_id, region, price) VALUES (1, 'US', 1.23);
  INSERT INTO prices (product_id, region, price) VALUES (1, 'DE', 4.56);
  INSERT INTO prices (product_id, region, price) VALUES (2, 'US', 5.55);
  INSERT INTO prices (product_id, region, price) VALUES (3, 'US', 5.78);
  INSERT INTO prices (product_id, region, price) VALUES (3, 'US', 9.99);
  INSERT INTO colors (code, name) VALUES ('CC1', 'red');
  INSERT INTO colors (code, name) VALUES ('CC2', 'green');
  INSERT INTO colors (code, name) VALUES ('CC3', 'blue');
  INSERT INTO colors (code, name) VALUES ('CC4', 'pink');
  INSERT INTO product_colors (product_id, color_code) VALUES (1, 'CC1');
  INSERT INTO product_colors (product_id, color_code) VALUES (1, 'CC2');
  INSERT INTO product_colors (product_id, color_code) VALUES (2, 'CC4');
  INSERT INTO product_colors (product_id, color_code) VALUES (3, 'CC2');
  INSERT INTO product_colors (product_id, color_code) VALUES (3, 'CC3');
</pre>
<p>(Be aware that not all databases are smart enough to track explicitly setting serial column values as shown in the INSERT statements above. Subsequent auto-generated serial values may conflict with the explicitly set serial column values already in the table. Values are set explicitly here to make the examples easier to follow. In &quot;real&quot; code, you should let the serial columns populate automatically.)</p>
<p>Finally, the classes in action:</p>

<pre>  $p = My::Product-&gt;new(id =&gt; 1)-&gt;load;
  print $p-&gt;vendor-&gt;name, &quot;\n&quot;; # &quot;V1&quot;
  # &quot;US: 1.23, DE: 4.56&quot;
  print join(', ', map { $_-&gt;region .': '. $_-&gt;price } $p-&gt;prices), &quot;\n&quot;;
  # &quot;red, green&quot;
  print join(', ', map { $_-&gt;name } $p-&gt;colors), &quot;\n&quot;;
</pre> <h2>AUTO-INIT EXAMPLE</h2>
<p>Using Rose::DB::Object's auto-initialization feature, the Perl code can be reduced to an absurd degree. Given the same database schema and data shown in the example above, consider the following classes:</p>

<pre>  package My::Auto::Color;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;auto_initialize;
  ...
  package My::Auto::Price;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;auto_initialize;
  ...
  package My::Auto::ProductColors;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;auto_initialize;
  ...
  package My::Auto::Vendor;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;auto_initialize;
  ...
  package My::Auto::Product;
  use base 'My::Object';
  __PACKAGE__-&gt;meta-&gt;auto_initialize;
</pre>
<p>Not a single table, column, foreign key, or relationship is specified, yet everything still works:</p>

<pre>  $p = My::Auto::Product-&gt;new(id =&gt; 1)-&gt;load;
  print $p-&gt;vendor-&gt;name, &quot;\n&quot;; # &quot;V1&quot;
  # &quot;US: 1.23, DE: 4.56&quot;
  print join(', ', map { $_-&gt;region .': '. $_-&gt;price } $p-&gt;prices), &quot;\n&quot;;
  # &quot;red, green&quot;
  print join(', ', map { $_-&gt;name } $p-&gt;colors), &quot;\n&quot;;
</pre>
<p>More precisely, everything still works <i>provided</i> that you load all the of the related modules. For example, if you load &quot;My::Auto::Product&quot; but don't load &quot;My::Auto::Price&quot; (either from within the &quot;My::Auto::Product&quot; class or in your program itself), then the &quot;My::Auto::Product&quot; will not have a prices() method (since your program will have no knowledge of the &quot;My::Auto::Price&quot; class). Use the loader if you want to set up a bunch of related classes automatically without worrying about this kind of thing.</p>
<p>Anyway, I don't recommend this kind of extreme approach, but it is an effective demonstration of the power of the convention manager.</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

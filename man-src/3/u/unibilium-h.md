---
title: "unibilium.h(3)"
name: "unibilium-h"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibilium-h/"
description: "unibilium.h – ncurses terminfo parser and utility functions"
---

<p>unibilium.h – ncurses terminfo parser and utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;unibilium.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This library provides functions and types to access terminal descriptions in the terminfo database (in the format used by ncurses). It can parse compiled terminfo entries from memory or files, access and modify their capabilities, and generate new terminfo entries.</p> <h3>Types</h3>
<p>The following types are provided:</p>
<dl> 
<dt>unibi_term</dt> 
<dd>The main type. It represents a terminfo entry. Most functions take a pointer to this structure.</dd> 
<dt>unibi_var_t</dt> 
<dd>A type that represents the values in format string operations, which are either integers or strings. Its exact representation is unspecified. <p>See <b>unibi_var_from_num</b>(3), <b>unibi_var_from_str</b>(3), <b>unibi_num_from_var</b>(3), <b>unibi_str_from_var</b>(3) for how to use values of this type.</p> <p>However, it is guaranteed that zero-initializing a &quot;unibi_var_t&quot; is equivalent to unibi_var_from_num(0).</p> </dd> 
<dt>enum unibi_boolean</dt> 
<dd>An enumeration of boolean capabilities. It has the following elements:</dd>
</dl> <dl> 
<dt>&quot;unibi_auto_left_margin&quot;</dt> 
 
<dt>&quot;unibi_auto_right_margin&quot;</dt> 
 
<dt>&quot;unibi_no_esc_ctlc&quot;</dt> 
 
<dt>&quot;unibi_ceol_standout_glitch&quot;</dt> 
 
<dt>&quot;unibi_eat_newline_glitch&quot;</dt> 
 
<dt>&quot;unibi_erase_overstrike&quot;</dt> 
 
<dt>&quot;unibi_generic_type&quot;</dt> 
 
<dt>&quot;unibi_hard_copy&quot;</dt> 
 
<dt>&quot;unibi_has_meta_key&quot;</dt> 
 
<dt>&quot;unibi_has_status_line&quot;</dt> 
 
<dt>&quot;unibi_insert_null_glitch&quot;</dt> 
 
<dt>&quot;unibi_memory_above&quot;</dt> 
 
<dt>&quot;unibi_memory_below&quot;</dt> 
 
<dt>&quot;unibi_move_insert_mode&quot;</dt> 
 
<dt>&quot;unibi_move_standout_mode&quot;</dt> 
 
<dt>&quot;unibi_over_strike&quot;</dt> 
 
<dt>&quot;unibi_status_line_esc_ok&quot;</dt> 
 
<dt>&quot;unibi_dest_tabs_magic_smso&quot;</dt> 
 
<dt>&quot;unibi_tilde_glitch&quot;</dt> 
 
<dt>&quot;unibi_transparent_underline&quot;</dt> 
 
<dt>&quot;unibi_xon_xoff&quot;</dt> 
 
<dt>&quot;unibi_needs_xon_xoff&quot;</dt> 
 
<dt>&quot;unibi_prtr_silent&quot;</dt> 
 
<dt>&quot;unibi_hard_cursor&quot;</dt> 
 
<dt>&quot;unibi_non_rev_rmcup&quot;</dt> 
 
<dt>&quot;unibi_no_pad_char&quot;</dt> 
 
<dt>&quot;unibi_non_dest_scroll_region&quot;</dt> 
 
<dt>&quot;unibi_can_change&quot;</dt> 
 
<dt>&quot;unibi_back_color_erase&quot;</dt> 
 
<dt>&quot;unibi_hue_lightness_saturation&quot;</dt> 
 
<dt>&quot;unibi_col_addr_glitch&quot;</dt> 
 
<dt>&quot;unibi_cr_cancels_micro_mode&quot;</dt> 
 
<dt>&quot;unibi_has_print_wheel&quot;</dt> 
 
<dt>&quot;unibi_row_addr_glitch&quot;</dt> 
 
<dt>&quot;unibi_semi_auto_right_margin&quot;</dt> 
 
<dt>&quot;unibi_cpi_changes_res&quot;</dt> 
 
<dt>&quot;unibi_lpi_changes_res&quot;</dt> 
 
<dt>&quot;unibi_backspaces_with_bs&quot;</dt> 
 
<dt>&quot;unibi_crt_no_scrolling&quot;</dt> 
 
<dt>&quot;unibi_no_correctly_working_cr&quot;</dt> 
 
<dt>&quot;unibi_gnu_has_meta_key&quot;</dt> 
 
<dt>&quot;unibi_linefeed_is_newline&quot;</dt> 
 
<dt>&quot;unibi_has_hardware_tabs&quot;</dt> 
 
<dt>&quot;unibi_return_does_clr_eol&quot;</dt> 

</dl> <p>The special values &quot;unibi_boolean_begin_&quot; and &quot;unibi_boolean_end_&quot; are provided to make it easier for programs to loop over all boolean capabilities. All of the enum values listed above are greater than &quot;unibi_boolean_begin_&quot; and less than &quot;unibi_boolean_end_&quot;.</p> <dl> 
<dt>enum unibi_numeric</dt> 
<dd>An enumeration of numeric capabilities. It has the following elements:</dd>
</dl> <dl> 
<dt>&quot;unibi_columns&quot;</dt> 
 
<dt>&quot;unibi_init_tabs&quot;</dt> 
 
<dt>&quot;unibi_lines&quot;</dt> 
 
<dt>&quot;unibi_lines_of_memory&quot;</dt> 
 
<dt>&quot;unibi_magic_cookie_glitch&quot;</dt> 
 
<dt>&quot;unibi_padding_baud_rate&quot;</dt> 
 
<dt>&quot;unibi_virtual_terminal&quot;</dt> 
 
<dt>&quot;unibi_width_status_line&quot;</dt> 
 
<dt>&quot;unibi_num_labels&quot;</dt> 
 
<dt>&quot;unibi_label_height&quot;</dt> 
 
<dt>&quot;unibi_label_width&quot;</dt> 
 
<dt>&quot;unibi_max_attributes&quot;</dt> 
 
<dt>&quot;unibi_maximum_windows&quot;</dt> 
 
<dt>&quot;unibi_max_colors&quot;</dt> 
 
<dt>&quot;unibi_max_pairs&quot;</dt> 
 
<dt>&quot;unibi_no_color_video&quot;</dt> 
 
<dt>&quot;unibi_buffer_capacity&quot;</dt> 
 
<dt>&quot;unibi_dot_vert_spacing&quot;</dt> 
 
<dt>&quot;unibi_dot_horz_spacing&quot;</dt> 
 
<dt>&quot;unibi_max_micro_address&quot;</dt> 
 
<dt>&quot;unibi_max_micro_jump&quot;</dt> 
 
<dt>&quot;unibi_micro_col_size&quot;</dt> 
 
<dt>&quot;unibi_micro_line_size&quot;</dt> 
 
<dt>&quot;unibi_number_of_pins&quot;</dt> 
 
<dt>&quot;unibi_output_res_char&quot;</dt> 
 
<dt>&quot;unibi_output_res_line&quot;</dt> 
 
<dt>&quot;unibi_output_res_horz_inch&quot;</dt> 
 
<dt>&quot;unibi_output_res_vert_inch&quot;</dt> 
 
<dt>&quot;unibi_print_rate&quot;</dt> 
 
<dt>&quot;unibi_wide_char_size&quot;</dt> 
 
<dt>&quot;unibi_buttons&quot;</dt> 
 
<dt>&quot;unibi_bit_image_entwining&quot;</dt> 
 
<dt>&quot;unibi_bit_image_type&quot;</dt> 
 
<dt>&quot;unibi_magic_cookie_glitch_ul&quot;</dt> 
 
<dt>&quot;unibi_carriage_return_delay&quot;</dt> 
 
<dt>&quot;unibi_new_line_delay&quot;</dt> 
 
<dt>&quot;unibi_backspace_delay&quot;</dt> 
 
<dt>&quot;unibi_horizontal_tab_delay&quot;</dt> 
 
<dt>&quot;unibi_number_of_function_keys&quot;</dt> 

</dl> <p>The special values &quot;unibi_numeric_begin_&quot; and &quot;unibi_numeric_end_&quot; are provided to make it easier for programs to loop over all numeric capabilities. All of the enum values listed above are greater than &quot;unibi_numeric_begin_&quot; and less than &quot;unibi_numeric_end_&quot;.</p> <dl> 
<dt>enum unibi_string</dt> 
<dd>An enumeration of string capabilities. It has the following elements:</dd>
</dl> <dl> 
<dt>&quot;unibi_back_tab&quot;</dt> 
 
<dt>&quot;unibi_bell&quot;</dt> 
 
<dt>&quot;unibi_carriage_return&quot;</dt> 
 
<dt>&quot;unibi_change_scroll_region&quot;</dt> 
 
<dt>&quot;unibi_clear_all_tabs&quot;</dt> 
 
<dt>&quot;unibi_clear_screen&quot;</dt> 
 
<dt>&quot;unibi_clr_eol&quot;</dt> 
 
<dt>&quot;unibi_clr_eos&quot;</dt> 
 
<dt>&quot;unibi_column_address&quot;</dt> 
 
<dt>&quot;unibi_command_character&quot;</dt> 
 
<dt>&quot;unibi_cursor_address&quot;</dt> 
 
<dt>&quot;unibi_cursor_down&quot;</dt> 
 
<dt>&quot;unibi_cursor_home&quot;</dt> 
 
<dt>&quot;unibi_cursor_invisible&quot;</dt> 
 
<dt>&quot;unibi_cursor_left&quot;</dt> 
 
<dt>&quot;unibi_cursor_mem_address&quot;</dt> 
 
<dt>&quot;unibi_cursor_normal&quot;</dt> 
 
<dt>&quot;unibi_cursor_right&quot;</dt> 
 
<dt>&quot;unibi_cursor_to_ll&quot;</dt> 
 
<dt>&quot;unibi_cursor_up&quot;</dt> 
 
<dt>&quot;unibi_cursor_visible&quot;</dt> 
 
<dt>&quot;unibi_delete_character&quot;</dt> 
 
<dt>&quot;unibi_delete_line&quot;</dt> 
 
<dt>&quot;unibi_dis_status_line&quot;</dt> 
 
<dt>&quot;unibi_down_half_line&quot;</dt> 
 
<dt>&quot;unibi_enter_alt_charset_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_blink_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_bold_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_ca_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_delete_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_dim_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_insert_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_secure_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_protected_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_reverse_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_standout_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_underline_mode&quot;</dt> 
 
<dt>&quot;unibi_erase_chars&quot;</dt> 
 
<dt>&quot;unibi_exit_alt_charset_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_attribute_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_ca_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_delete_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_insert_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_standout_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_underline_mode&quot;</dt> 
 
<dt>&quot;unibi_flash_screen&quot;</dt> 
 
<dt>&quot;unibi_form_feed&quot;</dt> 
 
<dt>&quot;unibi_from_status_line&quot;</dt> 
 
<dt>&quot;unibi_init_1string&quot;</dt> 
 
<dt>&quot;unibi_init_2string&quot;</dt> 
 
<dt>&quot;unibi_init_3string&quot;</dt> 
 
<dt>&quot;unibi_init_file&quot;</dt> 
 
<dt>&quot;unibi_insert_character&quot;</dt> 
 
<dt>&quot;unibi_insert_line&quot;</dt> 
 
<dt>&quot;unibi_insert_padding&quot;</dt> 
 
<dt>&quot;unibi_key_backspace&quot;</dt> 
 
<dt>&quot;unibi_key_catab&quot;</dt> 
 
<dt>&quot;unibi_key_clear&quot;</dt> 
 
<dt>&quot;unibi_key_ctab&quot;</dt> 
 
<dt>&quot;unibi_key_dc&quot;</dt> 
 
<dt>&quot;unibi_key_dl&quot;</dt> 
 
<dt>&quot;unibi_key_down&quot;</dt> 
 
<dt>&quot;unibi_key_eic&quot;</dt> 
 
<dt>&quot;unibi_key_eol&quot;</dt> 
 
<dt>&quot;unibi_key_eos&quot;</dt> 
 
<dt>&quot;unibi_key_f0&quot;</dt> 
 
<dt>&quot;unibi_key_f1&quot;</dt> 
 
<dt>&quot;unibi_key_f10&quot;</dt> 
 
<dt>&quot;unibi_key_f2&quot;</dt> 
 
<dt>&quot;unibi_key_f3&quot;</dt> 
 
<dt>&quot;unibi_key_f4&quot;</dt> 
 
<dt>&quot;unibi_key_f5&quot;</dt> 
 
<dt>&quot;unibi_key_f6&quot;</dt> 
 
<dt>&quot;unibi_key_f7&quot;</dt> 
 
<dt>&quot;unibi_key_f8&quot;</dt> 
 
<dt>&quot;unibi_key_f9&quot;</dt> 
 
<dt>&quot;unibi_key_home&quot;</dt> 
 
<dt>&quot;unibi_key_ic&quot;</dt> 
 
<dt>&quot;unibi_key_il&quot;</dt> 
 
<dt>&quot;unibi_key_left&quot;</dt> 
 
<dt>&quot;unibi_key_ll&quot;</dt> 
 
<dt>&quot;unibi_key_npage&quot;</dt> 
 
<dt>&quot;unibi_key_ppage&quot;</dt> 
 
<dt>&quot;unibi_key_right&quot;</dt> 
 
<dt>&quot;unibi_key_sf&quot;</dt> 
 
<dt>&quot;unibi_key_sr&quot;</dt> 
 
<dt>&quot;unibi_key_stab&quot;</dt> 
 
<dt>&quot;unibi_key_up&quot;</dt> 
 
<dt>&quot;unibi_keypad_local&quot;</dt> 
 
<dt>&quot;unibi_keypad_xmit&quot;</dt> 
 
<dt>&quot;unibi_lab_f0&quot;</dt> 
 
<dt>&quot;unibi_lab_f1&quot;</dt> 
 
<dt>&quot;unibi_lab_f10&quot;</dt> 
 
<dt>&quot;unibi_lab_f2&quot;</dt> 
 
<dt>&quot;unibi_lab_f3&quot;</dt> 
 
<dt>&quot;unibi_lab_f4&quot;</dt> 
 
<dt>&quot;unibi_lab_f5&quot;</dt> 
 
<dt>&quot;unibi_lab_f6&quot;</dt> 
 
<dt>&quot;unibi_lab_f7&quot;</dt> 
 
<dt>&quot;unibi_lab_f8&quot;</dt> 
 
<dt>&quot;unibi_lab_f9&quot;</dt> 
 
<dt>&quot;unibi_meta_off&quot;</dt> 
 
<dt>&quot;unibi_meta_on&quot;</dt> 
 
<dt>&quot;unibi_newline&quot;</dt> 
 
<dt>&quot;unibi_pad_char&quot;</dt> 
 
<dt>&quot;unibi_parm_dch&quot;</dt> 
 
<dt>&quot;unibi_parm_delete_line&quot;</dt> 
 
<dt>&quot;unibi_parm_down_cursor&quot;</dt> 
 
<dt>&quot;unibi_parm_ich&quot;</dt> 
 
<dt>&quot;unibi_parm_index&quot;</dt> 
 
<dt>&quot;unibi_parm_insert_line&quot;</dt> 
 
<dt>&quot;unibi_parm_left_cursor&quot;</dt> 
 
<dt>&quot;unibi_parm_right_cursor&quot;</dt> 
 
<dt>&quot;unibi_parm_rindex&quot;</dt> 
 
<dt>&quot;unibi_parm_up_cursor&quot;</dt> 
 
<dt>&quot;unibi_pkey_key&quot;</dt> 
 
<dt>&quot;unibi_pkey_local&quot;</dt> 
 
<dt>&quot;unibi_pkey_xmit&quot;</dt> 
 
<dt>&quot;unibi_print_screen&quot;</dt> 
 
<dt>&quot;unibi_prtr_off&quot;</dt> 
 
<dt>&quot;unibi_prtr_on&quot;</dt> 
 
<dt>&quot;unibi_repeat_char&quot;</dt> 
 
<dt>&quot;unibi_reset_1string&quot;</dt> 
 
<dt>&quot;unibi_reset_2string&quot;</dt> 
 
<dt>&quot;unibi_reset_3string&quot;</dt> 
 
<dt>&quot;unibi_reset_file&quot;</dt> 
 
<dt>&quot;unibi_restore_cursor&quot;</dt> 
 
<dt>&quot;unibi_row_address&quot;</dt> 
 
<dt>&quot;unibi_save_cursor&quot;</dt> 
 
<dt>&quot;unibi_scroll_forward&quot;</dt> 
 
<dt>&quot;unibi_scroll_reverse&quot;</dt> 
 
<dt>&quot;unibi_set_attributes&quot;</dt> 
 
<dt>&quot;unibi_set_tab&quot;</dt> 
 
<dt>&quot;unibi_set_window&quot;</dt> 
 
<dt>&quot;unibi_tab&quot;</dt> 
 
<dt>&quot;unibi_to_status_line&quot;</dt> 
 
<dt>&quot;unibi_underline_char&quot;</dt> 
 
<dt>&quot;unibi_up_half_line&quot;</dt> 
 
<dt>&quot;unibi_init_prog&quot;</dt> 
 
<dt>&quot;unibi_key_a1&quot;</dt> 
 
<dt>&quot;unibi_key_a3&quot;</dt> 
 
<dt>&quot;unibi_key_b2&quot;</dt> 
 
<dt>&quot;unibi_key_c1&quot;</dt> 
 
<dt>&quot;unibi_key_c3&quot;</dt> 
 
<dt>&quot;unibi_prtr_non&quot;</dt> 
 
<dt>&quot;unibi_char_padding&quot;</dt> 
 
<dt>&quot;unibi_acs_chars&quot;</dt> 
 
<dt>&quot;unibi_plab_norm&quot;</dt> 
 
<dt>&quot;unibi_key_btab&quot;</dt> 
 
<dt>&quot;unibi_enter_xon_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_xon_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_am_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_am_mode&quot;</dt> 
 
<dt>&quot;unibi_xon_character&quot;</dt> 
 
<dt>&quot;unibi_xoff_character&quot;</dt> 
 
<dt>&quot;unibi_ena_acs&quot;</dt> 
 
<dt>&quot;unibi_label_on&quot;</dt> 
 
<dt>&quot;unibi_label_off&quot;</dt> 
 
<dt>&quot;unibi_key_beg&quot;</dt> 
 
<dt>&quot;unibi_key_cancel&quot;</dt> 
 
<dt>&quot;unibi_key_close&quot;</dt> 
 
<dt>&quot;unibi_key_command&quot;</dt> 
 
<dt>&quot;unibi_key_copy&quot;</dt> 
 
<dt>&quot;unibi_key_create&quot;</dt> 
 
<dt>&quot;unibi_key_end&quot;</dt> 
 
<dt>&quot;unibi_key_enter&quot;</dt> 
 
<dt>&quot;unibi_key_exit&quot;</dt> 
 
<dt>&quot;unibi_key_find&quot;</dt> 
 
<dt>&quot;unibi_key_help&quot;</dt> 
 
<dt>&quot;unibi_key_mark&quot;</dt> 
 
<dt>&quot;unibi_key_message&quot;</dt> 
 
<dt>&quot;unibi_key_move&quot;</dt> 
 
<dt>&quot;unibi_key_next&quot;</dt> 
 
<dt>&quot;unibi_key_open&quot;</dt> 
 
<dt>&quot;unibi_key_options&quot;</dt> 
 
<dt>&quot;unibi_key_previous&quot;</dt> 
 
<dt>&quot;unibi_key_print&quot;</dt> 
 
<dt>&quot;unibi_key_redo&quot;</dt> 
 
<dt>&quot;unibi_key_reference&quot;</dt> 
 
<dt>&quot;unibi_key_refresh&quot;</dt> 
 
<dt>&quot;unibi_key_replace&quot;</dt> 
 
<dt>&quot;unibi_key_restart&quot;</dt> 
 
<dt>&quot;unibi_key_resume&quot;</dt> 
 
<dt>&quot;unibi_key_save&quot;</dt> 
 
<dt>&quot;unibi_key_suspend&quot;</dt> 
 
<dt>&quot;unibi_key_undo&quot;</dt> 
 
<dt>&quot;unibi_key_sbeg&quot;</dt> 
 
<dt>&quot;unibi_key_scancel&quot;</dt> 
 
<dt>&quot;unibi_key_scommand&quot;</dt> 
 
<dt>&quot;unibi_key_scopy&quot;</dt> 
 
<dt>&quot;unibi_key_screate&quot;</dt> 
 
<dt>&quot;unibi_key_sdc&quot;</dt> 
 
<dt>&quot;unibi_key_sdl&quot;</dt> 
 
<dt>&quot;unibi_key_select&quot;</dt> 
 
<dt>&quot;unibi_key_send&quot;</dt> 
 
<dt>&quot;unibi_key_seol&quot;</dt> 
 
<dt>&quot;unibi_key_sexit&quot;</dt> 
 
<dt>&quot;unibi_key_sfind&quot;</dt> 
 
<dt>&quot;unibi_key_shelp&quot;</dt> 
 
<dt>&quot;unibi_key_shome&quot;</dt> 
 
<dt>&quot;unibi_key_sic&quot;</dt> 
 
<dt>&quot;unibi_key_sleft&quot;</dt> 
 
<dt>&quot;unibi_key_smessage&quot;</dt> 
 
<dt>&quot;unibi_key_smove&quot;</dt> 
 
<dt>&quot;unibi_key_snext&quot;</dt> 
 
<dt>&quot;unibi_key_soptions&quot;</dt> 
 
<dt>&quot;unibi_key_sprevious&quot;</dt> 
 
<dt>&quot;unibi_key_sprint&quot;</dt> 
 
<dt>&quot;unibi_key_sredo&quot;</dt> 
 
<dt>&quot;unibi_key_sreplace&quot;</dt> 
 
<dt>&quot;unibi_key_sright&quot;</dt> 
 
<dt>&quot;unibi_key_srsume&quot;</dt> 
 
<dt>&quot;unibi_key_ssave&quot;</dt> 
 
<dt>&quot;unibi_key_ssuspend&quot;</dt> 
 
<dt>&quot;unibi_key_sundo&quot;</dt> 
 
<dt>&quot;unibi_req_for_input&quot;</dt> 
 
<dt>&quot;unibi_key_f11&quot;</dt> 
 
<dt>&quot;unibi_key_f12&quot;</dt> 
 
<dt>&quot;unibi_key_f13&quot;</dt> 
 
<dt>&quot;unibi_key_f14&quot;</dt> 
 
<dt>&quot;unibi_key_f15&quot;</dt> 
 
<dt>&quot;unibi_key_f16&quot;</dt> 
 
<dt>&quot;unibi_key_f17&quot;</dt> 
 
<dt>&quot;unibi_key_f18&quot;</dt> 
 
<dt>&quot;unibi_key_f19&quot;</dt> 
 
<dt>&quot;unibi_key_f20&quot;</dt> 
 
<dt>&quot;unibi_key_f21&quot;</dt> 
 
<dt>&quot;unibi_key_f22&quot;</dt> 
 
<dt>&quot;unibi_key_f23&quot;</dt> 
 
<dt>&quot;unibi_key_f24&quot;</dt> 
 
<dt>&quot;unibi_key_f25&quot;</dt> 
 
<dt>&quot;unibi_key_f26&quot;</dt> 
 
<dt>&quot;unibi_key_f27&quot;</dt> 
 
<dt>&quot;unibi_key_f28&quot;</dt> 
 
<dt>&quot;unibi_key_f29&quot;</dt> 
 
<dt>&quot;unibi_key_f30&quot;</dt> 
 
<dt>&quot;unibi_key_f31&quot;</dt> 
 
<dt>&quot;unibi_key_f32&quot;</dt> 
 
<dt>&quot;unibi_key_f33&quot;</dt> 
 
<dt>&quot;unibi_key_f34&quot;</dt> 
 
<dt>&quot;unibi_key_f35&quot;</dt> 
 
<dt>&quot;unibi_key_f36&quot;</dt> 
 
<dt>&quot;unibi_key_f37&quot;</dt> 
 
<dt>&quot;unibi_key_f38&quot;</dt> 
 
<dt>&quot;unibi_key_f39&quot;</dt> 
 
<dt>&quot;unibi_key_f40&quot;</dt> 
 
<dt>&quot;unibi_key_f41&quot;</dt> 
 
<dt>&quot;unibi_key_f42&quot;</dt> 
 
<dt>&quot;unibi_key_f43&quot;</dt> 
 
<dt>&quot;unibi_key_f44&quot;</dt> 
 
<dt>&quot;unibi_key_f45&quot;</dt> 
 
<dt>&quot;unibi_key_f46&quot;</dt> 
 
<dt>&quot;unibi_key_f47&quot;</dt> 
 
<dt>&quot;unibi_key_f48&quot;</dt> 
 
<dt>&quot;unibi_key_f49&quot;</dt> 
 
<dt>&quot;unibi_key_f50&quot;</dt> 
 
<dt>&quot;unibi_key_f51&quot;</dt> 
 
<dt>&quot;unibi_key_f52&quot;</dt> 
 
<dt>&quot;unibi_key_f53&quot;</dt> 
 
<dt>&quot;unibi_key_f54&quot;</dt> 
 
<dt>&quot;unibi_key_f55&quot;</dt> 
 
<dt>&quot;unibi_key_f56&quot;</dt> 
 
<dt>&quot;unibi_key_f57&quot;</dt> 
 
<dt>&quot;unibi_key_f58&quot;</dt> 
 
<dt>&quot;unibi_key_f59&quot;</dt> 
 
<dt>&quot;unibi_key_f60&quot;</dt> 
 
<dt>&quot;unibi_key_f61&quot;</dt> 
 
<dt>&quot;unibi_key_f62&quot;</dt> 
 
<dt>&quot;unibi_key_f63&quot;</dt> 
 
<dt>&quot;unibi_clr_bol&quot;</dt> 
 
<dt>&quot;unibi_clear_margins&quot;</dt> 
 
<dt>&quot;unibi_set_left_margin&quot;</dt> 
 
<dt>&quot;unibi_set_right_margin&quot;</dt> 
 
<dt>&quot;unibi_label_format&quot;</dt> 
 
<dt>&quot;unibi_set_clock&quot;</dt> 
 
<dt>&quot;unibi_display_clock&quot;</dt> 
 
<dt>&quot;unibi_remove_clock&quot;</dt> 
 
<dt>&quot;unibi_create_window&quot;</dt> 
 
<dt>&quot;unibi_goto_window&quot;</dt> 
 
<dt>&quot;unibi_hangup&quot;</dt> 
 
<dt>&quot;unibi_dial_phone&quot;</dt> 
 
<dt>&quot;unibi_quick_dial&quot;</dt> 
 
<dt>&quot;unibi_tone&quot;</dt> 
 
<dt>&quot;unibi_pulse&quot;</dt> 
 
<dt>&quot;unibi_flash_hook&quot;</dt> 
 
<dt>&quot;unibi_fixed_pause&quot;</dt> 
 
<dt>&quot;unibi_wait_tone&quot;</dt> 
 
<dt>&quot;unibi_user0&quot;</dt> 
 
<dt>&quot;unibi_user1&quot;</dt> 
 
<dt>&quot;unibi_user2&quot;</dt> 
 
<dt>&quot;unibi_user3&quot;</dt> 
 
<dt>&quot;unibi_user4&quot;</dt> 
 
<dt>&quot;unibi_user5&quot;</dt> 
 
<dt>&quot;unibi_user6&quot;</dt> 
 
<dt>&quot;unibi_user7&quot;</dt> 
 
<dt>&quot;unibi_user8&quot;</dt> 
 
<dt>&quot;unibi_user9&quot;</dt> 
 
<dt>&quot;unibi_orig_pair&quot;</dt> 
 
<dt>&quot;unibi_orig_colors&quot;</dt> 
 
<dt>&quot;unibi_initialize_color&quot;</dt> 
 
<dt>&quot;unibi_initialize_pair&quot;</dt> 
 
<dt>&quot;unibi_set_color_pair&quot;</dt> 
 
<dt>&quot;unibi_set_foreground&quot;</dt> 
 
<dt>&quot;unibi_set_background&quot;</dt> 
 
<dt>&quot;unibi_change_char_pitch&quot;</dt> 
 
<dt>&quot;unibi_change_line_pitch&quot;</dt> 
 
<dt>&quot;unibi_change_res_horz&quot;</dt> 
 
<dt>&quot;unibi_change_res_vert&quot;</dt> 
 
<dt>&quot;unibi_define_char&quot;</dt> 
 
<dt>&quot;unibi_enter_doublewide_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_draft_quality&quot;</dt> 
 
<dt>&quot;unibi_enter_italics_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_leftward_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_micro_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_near_letter_quality&quot;</dt> 
 
<dt>&quot;unibi_enter_normal_quality&quot;</dt> 
 
<dt>&quot;unibi_enter_shadow_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_subscript_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_superscript_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_upward_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_doublewide_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_italics_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_leftward_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_micro_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_shadow_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_subscript_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_superscript_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_upward_mode&quot;</dt> 
 
<dt>&quot;unibi_micro_column_address&quot;</dt> 
 
<dt>&quot;unibi_micro_down&quot;</dt> 
 
<dt>&quot;unibi_micro_left&quot;</dt> 
 
<dt>&quot;unibi_micro_right&quot;</dt> 
 
<dt>&quot;unibi_micro_row_address&quot;</dt> 
 
<dt>&quot;unibi_micro_up&quot;</dt> 
 
<dt>&quot;unibi_order_of_pins&quot;</dt> 
 
<dt>&quot;unibi_parm_down_micro&quot;</dt> 
 
<dt>&quot;unibi_parm_left_micro&quot;</dt> 
 
<dt>&quot;unibi_parm_right_micro&quot;</dt> 
 
<dt>&quot;unibi_parm_up_micro&quot;</dt> 
 
<dt>&quot;unibi_select_char_set&quot;</dt> 
 
<dt>&quot;unibi_set_bottom_margin&quot;</dt> 
 
<dt>&quot;unibi_set_bottom_margin_parm&quot;</dt> 
 
<dt>&quot;unibi_set_left_margin_parm&quot;</dt> 
 
<dt>&quot;unibi_set_right_margin_parm&quot;</dt> 
 
<dt>&quot;unibi_set_top_margin&quot;</dt> 
 
<dt>&quot;unibi_set_top_margin_parm&quot;</dt> 
 
<dt>&quot;unibi_start_bit_image&quot;</dt> 
 
<dt>&quot;unibi_start_char_set_def&quot;</dt> 
 
<dt>&quot;unibi_stop_bit_image&quot;</dt> 
 
<dt>&quot;unibi_stop_char_set_def&quot;</dt> 
 
<dt>&quot;unibi_subscript_characters&quot;</dt> 
 
<dt>&quot;unibi_superscript_characters&quot;</dt> 
 
<dt>&quot;unibi_these_cause_cr&quot;</dt> 
 
<dt>&quot;unibi_zero_motion&quot;</dt> 
 
<dt>&quot;unibi_char_set_names&quot;</dt> 
 
<dt>&quot;unibi_key_mouse&quot;</dt> 
 
<dt>&quot;unibi_mouse_info&quot;</dt> 
 
<dt>&quot;unibi_req_mouse_pos&quot;</dt> 
 
<dt>&quot;unibi_get_mouse&quot;</dt> 
 
<dt>&quot;unibi_set_a_foreground&quot;</dt> 
 
<dt>&quot;unibi_set_a_background&quot;</dt> 
 
<dt>&quot;unibi_pkey_plab&quot;</dt> 
 
<dt>&quot;unibi_device_type&quot;</dt> 
 
<dt>&quot;unibi_code_set_init&quot;</dt> 
 
<dt>&quot;unibi_set0_des_seq&quot;</dt> 
 
<dt>&quot;unibi_set1_des_seq&quot;</dt> 
 
<dt>&quot;unibi_set2_des_seq&quot;</dt> 
 
<dt>&quot;unibi_set3_des_seq&quot;</dt> 
 
<dt>&quot;unibi_set_lr_margin&quot;</dt> 
 
<dt>&quot;unibi_set_tb_margin&quot;</dt> 
 
<dt>&quot;unibi_bit_image_repeat&quot;</dt> 
 
<dt>&quot;unibi_bit_image_newline&quot;</dt> 
 
<dt>&quot;unibi_bit_image_carriage_return&quot;</dt> 
 
<dt>&quot;unibi_color_names&quot;</dt> 
 
<dt>&quot;unibi_define_bit_image_region&quot;</dt> 
 
<dt>&quot;unibi_end_bit_image_region&quot;</dt> 
 
<dt>&quot;unibi_set_color_band&quot;</dt> 
 
<dt>&quot;unibi_set_page_length&quot;</dt> 
 
<dt>&quot;unibi_display_pc_char&quot;</dt> 
 
<dt>&quot;unibi_enter_pc_charset_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_pc_charset_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_scancode_mode&quot;</dt> 
 
<dt>&quot;unibi_exit_scancode_mode&quot;</dt> 
 
<dt>&quot;unibi_pc_term_options&quot;</dt> 
 
<dt>&quot;unibi_scancode_escape&quot;</dt> 
 
<dt>&quot;unibi_alt_scancode_esc&quot;</dt> 
 
<dt>&quot;unibi_enter_horizontal_hl_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_left_hl_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_low_hl_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_right_hl_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_top_hl_mode&quot;</dt> 
 
<dt>&quot;unibi_enter_vertical_hl_mode&quot;</dt> 
 
<dt>&quot;unibi_set_a_attributes&quot;</dt> 
 
<dt>&quot;unibi_set_pglen_inch&quot;</dt> 
 
<dt>&quot;unibi_termcap_init2&quot;</dt> 
 
<dt>&quot;unibi_termcap_reset&quot;</dt> 
 
<dt>&quot;unibi_linefeed_if_not_lf&quot;</dt> 
 
<dt>&quot;unibi_backspace_if_not_bs&quot;</dt> 
 
<dt>&quot;unibi_other_non_function_keys&quot;</dt> 
 
<dt>&quot;unibi_arrow_key_map&quot;</dt> 
 
<dt>&quot;unibi_acs_ulcorner&quot;</dt> 
 
<dt>&quot;unibi_acs_llcorner&quot;</dt> 
 
<dt>&quot;unibi_acs_urcorner&quot;</dt> 
 
<dt>&quot;unibi_acs_lrcorner&quot;</dt> 
 
<dt>&quot;unibi_acs_ltee&quot;</dt> 
 
<dt>&quot;unibi_acs_rtee&quot;</dt> 
 
<dt>&quot;unibi_acs_btee&quot;</dt> 
 
<dt>&quot;unibi_acs_ttee&quot;</dt> 
 
<dt>&quot;unibi_acs_hline&quot;</dt> 
 
<dt>&quot;unibi_acs_vline&quot;</dt> 
 
<dt>&quot;unibi_acs_plus&quot;</dt> 
 
<dt>&quot;unibi_memory_lock&quot;</dt> 
 
<dt>&quot;unibi_memory_unlock&quot;</dt> 
 
<dt>&quot;unibi_box_chars_1&quot;</dt> 

</dl> <p>The special values &quot;unibi_string_begin_&quot; and &quot;unibi_string_end_&quot; are provided to make it easier for programs to loop over all string capabilities. All of the enum values listed above are greater than &quot;unibi_string_begin_&quot; and less than &quot;unibi_string_end_&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5), <b>unibi_dummy</b>(3), <b>unibi_from_mem</b>(3), <b>unibi_destroy</b>(3), <b>unibi_dump</b>(3), <b>unibi_get_name</b>(3), <b>unibi_set_name</b>(3), <b>unibi_get_aliases</b>(3), <b>unibi_set_aliases</b>(3), <b>unibi_get_bool</b>(3), <b>unibi_set_bool</b>(3), <b>unibi_get_num</b>(3), <b>unibi_set_num</b>(3), <b>unibi_get_str</b>(3), <b>unibi_set_str</b>(3), <b>unibi_from_fp</b>(3), <b>unibi_from_fd</b>(3), <b>unibi_from_file</b>(3), <b>unibi_from_term</b>(3), <b>unibi_from_env</b>(3), <b>unibi_terminfo_dirs</b>(3), <b>unibi_name_bool</b>(3), <b>unibi_short_name_bool</b>(3), <b>unibi_name_num</b>(3), <b>unibi_short_name_num</b>(3), <b>unibi_name_str</b>(3), <b>unibi_short_name_str</b>(3), <b>unibi_count_ext_bool</b>(3), <b>unibi_count_ext_num</b>(3), <b>unibi_count_ext_str</b>(3), <b>unibi_get_ext_bool</b>(3), <b>unibi_get_ext_num</b>(3), <b>unibi_get_ext_str</b>(3), <b>unibi_set_ext_bool</b>(3), <b>unibi_set_ext_num</b>(3), <b>unibi_set_ext_str</b>(3), <b>unibi_get_ext_bool_name</b>(3), <b>unibi_get_ext_num_name</b>(3), <b>unibi_get_ext_str_name</b>(3), <b>unibi_set_ext_bool_name</b>(3), <b>unibi_set_ext_num_name</b>(3), <b>unibi_set_ext_str_name</b>(3), <b>unibi_add_ext_bool</b>(3), <b>unibi_add_ext_num</b>(3), <b>unibi_add_ext_str</b>(3), <b>unibi_del_ext_bool</b>(3), <b>unibi_del_ext_num</b>(3), <b>unibi_del_ext_str</b>(3), <b>unibi_var_from_num</b>(3), <b>unibi_var_from_str</b>(3), <b>unibi_num_from_var</b>(3), <b>unibi_str_from_var</b>(3), <b>unibi_format</b>(3), <b>unibi_run</b>(3)</p>

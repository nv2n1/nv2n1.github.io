---
title: "brlapi_keycode_t(3)"
name: "brlapi_keycode_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_keycode_t/"
description: "brlapi_keycodes – Types and Defines for \\e BrlAPI Key Codes"
---

<p>brlapi_keycodes – Types and Defines for \e BrlAPI Key Codes</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define BRLAPI_KEYCODE_C(value)
#define BRLAPI_PRIxKEYCODE PRIx64
#define BRLAPI_PRIuKEYCODE PRIu64
#define BRLAPI_KEY_MAX UINT64_C(0XFFFFFFFFFFFFFFFF)
#define BRLAPI_KEY_FLAGS_MASK UINT64_C(0XFFFFFFFF00000000)
#define BRLAPI_KEY_FLAGS_SHIFT 32
#define BRLAPI_KEY_FLG(v)
#define BRLAPI_KEY_FLG_MOD1 BRLAPI_KEY_FLG(0x00000008)
#define BRLAPI_KEY_FLG_MOD2 BRLAPI_KEY_FLG(0x00000010)
#define BRLAPI_KEY_FLG_MOD3 BRLAPI_KEY_FLG(0x00000020)
#define BRLAPI_KEY_FLG_MOD4 BRLAPI_KEY_FLG(0x00000040)
#define BRLAPI_KEY_FLG_MOD5 BRLAPI_KEY_FLG(0x00000080)
#define BRLAPI_KEY_TYPE_MASK UINT64_C(0X00000000E0000000)
#define BRLAPI_KEY_TYPE_SHIFT 29
#define BRLAPI_KEY_TYPE_CMD UINT64_C(0X0000000020000000)
#define BRLAPI_KEY_TYPE_SYM UINT64_C(0X0000000000000000)
#define BRLAPI_KEY_CODE_MASK UINT64_C(0X000000001FFFFFFF)
#define BRLAPI_KEY_CODE_SHIFT 0
#define BRLAPI_KEY_CMD_BLK_MASK UINT64_C(0X1FFF0000)
#define BRLAPI_KEY_CMD_BLK_SHIFT 16
#define BRLAPI_KEY_CMD_ARG_MASK UINT64_C(0X0000FFFF)
#define BRLAPI_KEY_CMD_ARG_SHIFT 0
#define BRLAPI_KEY_CMD(v)
#define BRLAPI_KEY_SYM_BACKSPACE UINT64_C(0X0000FF08)
#define BRLAPI_KEY_SYM_TAB UINT64_C(0X0000FF09)
#define BRLAPI_KEY_SYM_LINEFEED UINT64_C(0X0000FF0D)
#define BRLAPI_KEY_SYM_ESCAPE UINT64_C(0X0000FF1B)
#define BRLAPI_KEY_SYM_HOME UINT64_C(0X0000FF50)
#define BRLAPI_KEY_SYM_LEFT UINT64_C(0X0000FF51)
#define BRLAPI_KEY_SYM_UP UINT64_C(0X0000FF52)
#define BRLAPI_KEY_SYM_RIGHT UINT64_C(0X0000FF53)
#define BRLAPI_KEY_SYM_DOWN UINT64_C(0X0000FF54)
#define BRLAPI_KEY_SYM_PAGE_UP UINT64_C(0X0000FF55)
#define BRLAPI_KEY_SYM_PAGE_DOWN UINT64_C(0X0000FF56)
#define BRLAPI_KEY_SYM_END UINT64_C(0X0000FF57)
#define BRLAPI_KEY_SYM_INSERT UINT64_C(0X0000FF63)
#define BRLAPI_KEY_SYM_FUNCTION UINT64_C(0X0000FFBE)
#define BRLAPI_KEY_SYM_DELETE UINT64_C(0X0000FFFF)
#define BRLAPI_KEY_SYM_UNICODE UINT64_C(0X01000000)
#define BRLAPI_DRV_KEY_PRESS BRLAPI_KEYCODE_C(0X8000000000000000)
#define BRLAPI_DRV_KEY_NUMBER_SHIFT 0
#define BRLAPI_DRV_KEY_NUMBER_MASK 0XFF
#define BRLAPI_DRV_KEY_NUMBER(code)
#define BRLAPI_DRV_KEY_GROUP_SHIFT 8
#define BRLAPI_DRV_KEY_GROUP_MASK 0XFF00
#define BRLAPI_DRV_KEY_GROUP(code)
#define BRLAPI_DRV_KEY_VALUE_MASK (BRLAPI_DRV_KEY_GROUP_MASK | BRLAPI_DRV_KEY_NUMBER_MASK)
#define BRLAPI_DRV_KEY_NUMBER_ANY 0XFF</code></pre><h3>Typedefs</h3><pre><code>typedef uint64_t brlapi_keyCode_t
#define BRLAPI_KEY_CMD_NOOP (BRLAPI_KEY_CMD(0) + 0)
#define BRLAPI_KEY_CMD_LNUP (BRLAPI_KEY_CMD(0) + 1)
#define BRLAPI_KEY_CMD_LNDN (BRLAPI_KEY_CMD(0) + 2)
#define BRLAPI_KEY_CMD_WINUP (BRLAPI_KEY_CMD(0) + 3)
#define BRLAPI_KEY_CMD_WINDN (BRLAPI_KEY_CMD(0) + 4)
#define BRLAPI_KEY_CMD_PRDIFLN (BRLAPI_KEY_CMD(0) + 5)
#define BRLAPI_KEY_CMD_NXDIFLN (BRLAPI_KEY_CMD(0) + 6)
#define BRLAPI_KEY_CMD_ATTRUP (BRLAPI_KEY_CMD(0) + 7)
#define BRLAPI_KEY_CMD_ATTRDN (BRLAPI_KEY_CMD(0) + 8)
#define BRLAPI_KEY_CMD_TOP (BRLAPI_KEY_CMD(0) + 9)
#define BRLAPI_KEY_CMD_BOT (BRLAPI_KEY_CMD(0) + 10)
#define BRLAPI_KEY_CMD_TOP_LEFT (BRLAPI_KEY_CMD(0) + 11)
#define BRLAPI_KEY_CMD_BOT_LEFT (BRLAPI_KEY_CMD(0) + 12)
#define BRLAPI_KEY_CMD_PRPGRPH (BRLAPI_KEY_CMD(0) + 13)
#define BRLAPI_KEY_CMD_NXPGRPH (BRLAPI_KEY_CMD(0) + 14)
#define BRLAPI_KEY_CMD_PRPROMPT (BRLAPI_KEY_CMD(0) + 15)
#define BRLAPI_KEY_CMD_NXPROMPT (BRLAPI_KEY_CMD(0) + 16)
#define BRLAPI_KEY_CMD_PRSEARCH (BRLAPI_KEY_CMD(0) + 17)
#define BRLAPI_KEY_CMD_NXSEARCH (BRLAPI_KEY_CMD(0) + 18)
#define BRLAPI_KEY_CMD_CHRLT (BRLAPI_KEY_CMD(0) + 19)
#define BRLAPI_KEY_CMD_CHRRT (BRLAPI_KEY_CMD(0) + 20)
#define BRLAPI_KEY_CMD_HWINLT (BRLAPI_KEY_CMD(0) + 21)
#define BRLAPI_KEY_CMD_HWINRT (BRLAPI_KEY_CMD(0) + 22)
#define BRLAPI_KEY_CMD_FWINLT (BRLAPI_KEY_CMD(0) + 23)
#define BRLAPI_KEY_CMD_FWINRT (BRLAPI_KEY_CMD(0) + 24)
#define BRLAPI_KEY_CMD_FWINLTSKIP (BRLAPI_KEY_CMD(0) + 25)
#define BRLAPI_KEY_CMD_FWINRTSKIP (BRLAPI_KEY_CMD(0) + 26)
#define BRLAPI_KEY_CMD_LNBEG (BRLAPI_KEY_CMD(0) + 27)
#define BRLAPI_KEY_CMD_LNEND (BRLAPI_KEY_CMD(0) + 28)
#define BRLAPI_KEY_CMD_HOME (BRLAPI_KEY_CMD(0) + 29)
#define BRLAPI_KEY_CMD_BACK (BRLAPI_KEY_CMD(0) + 30)
#define BRLAPI_KEY_CMD_RETURN (BRLAPI_KEY_CMD(0) + 31)
#define BRLAPI_KEY_CMD_FREEZE (BRLAPI_KEY_CMD(0) + 32)
#define BRLAPI_KEY_CMD_DISPMD (BRLAPI_KEY_CMD(0) + 33)
#define BRLAPI_KEY_CMD_SIXDOTS (BRLAPI_KEY_CMD(0) + 34)
#define BRLAPI_KEY_CMD_SLIDEWIN (BRLAPI_KEY_CMD(0) + 35)
#define BRLAPI_KEY_CMD_SKPIDLNS (BRLAPI_KEY_CMD(0) + 36)
#define BRLAPI_KEY_CMD_SKPBLNKWINS (BRLAPI_KEY_CMD(0) + 37)
#define BRLAPI_KEY_CMD_CSRVIS (BRLAPI_KEY_CMD(0) + 38)
#define BRLAPI_KEY_CMD_CSRHIDE (BRLAPI_KEY_CMD(0) + 39)
#define BRLAPI_KEY_CMD_CSRTRK (BRLAPI_KEY_CMD(0) + 40)
#define BRLAPI_KEY_CMD_CSRSIZE (BRLAPI_KEY_CMD(0) + 41)
#define BRLAPI_KEY_CMD_CSRBLINK (BRLAPI_KEY_CMD(0) + 42)
#define BRLAPI_KEY_CMD_ATTRVIS (BRLAPI_KEY_CMD(0) + 43)
#define BRLAPI_KEY_CMD_ATTRBLINK (BRLAPI_KEY_CMD(0) + 44)
#define BRLAPI_KEY_CMD_CAPBLINK (BRLAPI_KEY_CMD(0) + 45)
#define BRLAPI_KEY_CMD_TUNES (BRLAPI_KEY_CMD(0) + 46)
#define BRLAPI_KEY_CMD_AUTOREPEAT (BRLAPI_KEY_CMD(0) + 47)
#define BRLAPI_KEY_CMD_AUTOSPEAK (BRLAPI_KEY_CMD(0) + 48)
#define BRLAPI_KEY_CMD_HELP (BRLAPI_KEY_CMD(0) + 49)
#define BRLAPI_KEY_CMD_INFO (BRLAPI_KEY_CMD(0) + 50)
#define BRLAPI_KEY_CMD_LEARN (BRLAPI_KEY_CMD(0) + 51)
#define BRLAPI_KEY_CMD_PREFMENU (BRLAPI_KEY_CMD(0) + 52)
#define BRLAPI_KEY_CMD_PREFSAVE (BRLAPI_KEY_CMD(0) + 53)
#define BRLAPI_KEY_CMD_PREFLOAD (BRLAPI_KEY_CMD(0) + 54)
#define BRLAPI_KEY_CMD_MENU_FIRST_ITEM (BRLAPI_KEY_CMD(0) + 55)
#define BRLAPI_KEY_CMD_MENU_LAST_ITEM (BRLAPI_KEY_CMD(0) + 56)
#define BRLAPI_KEY_CMD_MENU_PREV_ITEM (BRLAPI_KEY_CMD(0) + 57)
#define BRLAPI_KEY_CMD_MENU_NEXT_ITEM (BRLAPI_KEY_CMD(0) + 58)
#define BRLAPI_KEY_CMD_MENU_PREV_SETTING (BRLAPI_KEY_CMD(0) + 59)
#define BRLAPI_KEY_CMD_MENU_NEXT_SETTING (BRLAPI_KEY_CMD(0) + 60)
#define BRLAPI_KEY_CMD_MUTE (BRLAPI_KEY_CMD(0) + 61)
#define BRLAPI_KEY_CMD_SPKHOME (BRLAPI_KEY_CMD(0) + 62)
#define BRLAPI_KEY_CMD_SAY_LINE (BRLAPI_KEY_CMD(0) + 63)
#define BRLAPI_KEY_CMD_SAY_ABOVE (BRLAPI_KEY_CMD(0) + 64)
#define BRLAPI_KEY_CMD_SAY_BELOW (BRLAPI_KEY_CMD(0) + 65)
#define BRLAPI_KEY_CMD_SAY_SLOWER (BRLAPI_KEY_CMD(0) + 66)
#define BRLAPI_KEY_CMD_SAY_FASTER (BRLAPI_KEY_CMD(0) + 67)
#define BRLAPI_KEY_CMD_SAY_SOFTER (BRLAPI_KEY_CMD(0) + 68)
#define BRLAPI_KEY_CMD_SAY_LOUDER (BRLAPI_KEY_CMD(0) + 69)
#define BRLAPI_KEY_CMD_SWITCHVT_PREV (BRLAPI_KEY_CMD(0) + 70)
#define BRLAPI_KEY_CMD_SWITCHVT_NEXT (BRLAPI_KEY_CMD(0) + 71)
#define BRLAPI_KEY_CMD_CSRJMP_VERT (BRLAPI_KEY_CMD(0) + 72)
#define BRLAPI_KEY_CMD_PASTE (BRLAPI_KEY_CMD(0) + 73)
#define BRLAPI_KEY_CMD_RESTARTBRL (BRLAPI_KEY_CMD(0) + 74)
#define BRLAPI_KEY_CMD_RESTARTSPEECH (BRLAPI_KEY_CMD(0) + 75)
#define BRLAPI_KEY_CMD_OFFLINE (BRLAPI_KEY_CMD(0) + 76)
#define BRLAPI_KEY_CMD_SHIFT (BRLAPI_KEY_CMD(0) + 77)
#define BRLAPI_KEY_CMD_UPPER (BRLAPI_KEY_CMD(0) + 78)
#define BRLAPI_KEY_CMD_CONTROL (BRLAPI_KEY_CMD(0) + 79)
#define BRLAPI_KEY_CMD_META (BRLAPI_KEY_CMD(0) + 80)
#define BRLAPI_KEY_CMD_TIME (BRLAPI_KEY_CMD(0) + 81)
#define BRLAPI_KEY_CMD_MENU_PREV_LEVEL (BRLAPI_KEY_CMD(0) + 82)
#define BRLAPI_KEY_CMD_ASPK_SEL_LINE (BRLAPI_KEY_CMD(0) + 83)
#define BRLAPI_KEY_CMD_ASPK_SEL_CHAR (BRLAPI_KEY_CMD(0) + 84)
#define BRLAPI_KEY_CMD_ASPK_INS_CHARS (BRLAPI_KEY_CMD(0) + 85)
#define BRLAPI_KEY_CMD_ASPK_DEL_CHARS (BRLAPI_KEY_CMD(0) + 86)
#define BRLAPI_KEY_CMD_ASPK_REP_CHARS (BRLAPI_KEY_CMD(0) + 87)
#define BRLAPI_KEY_CMD_ASPK_CMP_WORDS (BRLAPI_KEY_CMD(0) + 88)
#define BRLAPI_KEY_CMD_SPEAK_CURR_CHAR (BRLAPI_KEY_CMD(0) + 89)
#define BRLAPI_KEY_CMD_SPEAK_PREV_CHAR (BRLAPI_KEY_CMD(0) + 90)
#define BRLAPI_KEY_CMD_SPEAK_NEXT_CHAR (BRLAPI_KEY_CMD(0) + 91)
#define BRLAPI_KEY_CMD_SPEAK_CURR_WORD (BRLAPI_KEY_CMD(0) + 92)
#define BRLAPI_KEY_CMD_SPEAK_PREV_WORD (BRLAPI_KEY_CMD(0) + 93)
#define BRLAPI_KEY_CMD_SPEAK_NEXT_WORD (BRLAPI_KEY_CMD(0) + 94)
#define BRLAPI_KEY_CMD_SPEAK_CURR_LINE (BRLAPI_KEY_CMD(0) + 95)
#define BRLAPI_KEY_CMD_SPEAK_PREV_LINE (BRLAPI_KEY_CMD(0) + 96)
#define BRLAPI_KEY_CMD_SPEAK_NEXT_LINE (BRLAPI_KEY_CMD(0) + 97)
#define BRLAPI_KEY_CMD_SPEAK_FRST_CHAR (BRLAPI_KEY_CMD(0) + 98)
#define BRLAPI_KEY_CMD_SPEAK_LAST_CHAR (BRLAPI_KEY_CMD(0) + 99)
#define BRLAPI_KEY_CMD_SPEAK_FRST_LINE (BRLAPI_KEY_CMD(0) + 100)
#define BRLAPI_KEY_CMD_SPEAK_LAST_LINE (BRLAPI_KEY_CMD(0) + 101)
#define BRLAPI_KEY_CMD_DESC_CURR_CHAR (BRLAPI_KEY_CMD(0) + 102)
#define BRLAPI_KEY_CMD_SPELL_CURR_WORD (BRLAPI_KEY_CMD(0) + 103)
#define BRLAPI_KEY_CMD_ROUTE_CURR_LOCN (BRLAPI_KEY_CMD(0) + 104)
#define BRLAPI_KEY_CMD_SPEAK_CURR_LOCN (BRLAPI_KEY_CMD(0) + 105)
#define BRLAPI_KEY_CMD_SHOW_CURR_LOCN (BRLAPI_KEY_CMD(0) + 106)
#define BRLAPI_KEY_CMD_CLIP_SAVE (BRLAPI_KEY_CMD(0) + 107)
#define BRLAPI_KEY_CMD_CLIP_RESTORE (BRLAPI_KEY_CMD(0) + 108)
#define BRLAPI_KEY_CMD_BRLUCDOTS (BRLAPI_KEY_CMD(0) + 109)
#define BRLAPI_KEY_CMD_BRLKBD (BRLAPI_KEY_CMD(0) + 110)
#define BRLAPI_KEY_CMD_UNSTICK (BRLAPI_KEY_CMD(0) + 111)
#define BRLAPI_KEY_CMD_ALTGR (BRLAPI_KEY_CMD(0) + 112)
#define BRLAPI_KEY_CMD_GUI (BRLAPI_KEY_CMD(0) + 113)
#define BRLAPI_KEY_CMD_BRL_STOP (BRLAPI_KEY_CMD(0) + 114)
#define BRLAPI_KEY_CMD_BRL_START (BRLAPI_KEY_CMD(0) + 115)
#define BRLAPI_KEY_CMD_SPK_STOP (BRLAPI_KEY_CMD(0) + 116)
#define BRLAPI_KEY_CMD_SPK_START (BRLAPI_KEY_CMD(0) + 117)
#define BRLAPI_KEY_CMD_SCR_STOP (BRLAPI_KEY_CMD(0) + 118)
#define BRLAPI_KEY_CMD_SCR_START (BRLAPI_KEY_CMD(0) + 119)
#define BRLAPI_KEY_CMD_SELECTVT_PREV (BRLAPI_KEY_CMD(0) + 120)
#define BRLAPI_KEY_CMD_SELECTVT_NEXT (BRLAPI_KEY_CMD(0) + 121)
#define BRLAPI_KEY_CMD_PRNBWIN (BRLAPI_KEY_CMD(0) + 122)
#define BRLAPI_KEY_CMD_NXNBWIN (BRLAPI_KEY_CMD(0) + 123)
#define BRLAPI_KEY_CMD_TOUCH_NAV (BRLAPI_KEY_CMD(0) + 124)
#define BRLAPI_KEY_CMD_SPEAK_INDENT (BRLAPI_KEY_CMD(0) + 125)
#define BRLAPI_KEY_CMD_ASPK_INDENT (BRLAPI_KEY_CMD(0) + 126)
#define BRLAPI_KEY_CMD_REFRESH (BRLAPI_KEY_CMD(0) + 127)
#define BRLAPI_KEY_CMD_INDICATORS (BRLAPI_KEY_CMD(0) + 128)
#define BRLAPI_KEY_CMD_TXTSEL_CLEAR (BRLAPI_KEY_CMD(0) + 129)
#define BRLAPI_KEY_CMD_TXTSEL_ALL (BRLAPI_KEY_CMD(0) + 130)
#define BRLAPI_KEY_CMD_HOST_COPY (BRLAPI_KEY_CMD(0) + 131)
#define BRLAPI_KEY_CMD_HOST_CUT (BRLAPI_KEY_CMD(0) + 132)
#define BRLAPI_KEY_CMD_HOST_PASTE (BRLAPI_KEY_CMD(0) + 133)
#define BRLAPI_KEY_CMD_GUI_TITLE (BRLAPI_KEY_CMD(0) + 134)
#define BRLAPI_KEY_CMD_GUI_BRL_ACTIONS (BRLAPI_KEY_CMD(0) + 135)
#define BRLAPI_KEY_CMD_GUI_HOME (BRLAPI_KEY_CMD(0) + 136)
#define BRLAPI_KEY_CMD_GUI_BACK (BRLAPI_KEY_CMD(0) + 137)
#define BRLAPI_KEY_CMD_GUI_DEV_SETTINGS (BRLAPI_KEY_CMD(0) + 138)
#define BRLAPI_KEY_CMD_GUI_DEV_OPTIONS (BRLAPI_KEY_CMD(0) + 139)
#define BRLAPI_KEY_CMD_GUI_APP_LIST (BRLAPI_KEY_CMD(0) + 140)
#define BRLAPI_KEY_CMD_GUI_APP_MENU (BRLAPI_KEY_CMD(0) + 141)
#define BRLAPI_KEY_CMD_GUI_APP_ALERTS (BRLAPI_KEY_CMD(0) + 142)
#define BRLAPI_KEY_CMD_GUI_AREA_ACTV (BRLAPI_KEY_CMD(0) + 143)
#define BRLAPI_KEY_CMD_GUI_AREA_PREV (BRLAPI_KEY_CMD(0) + 144)
#define BRLAPI_KEY_CMD_GUI_AREA_NEXT (BRLAPI_KEY_CMD(0) + 145)
#define BRLAPI_KEY_CMD_GUI_ITEM_FRST (BRLAPI_KEY_CMD(0) + 146)
#define BRLAPI_KEY_CMD_GUI_ITEM_PREV (BRLAPI_KEY_CMD(0) + 147)
#define BRLAPI_KEY_CMD_GUI_ITEM_NEXT (BRLAPI_KEY_CMD(0) + 148)
#define BRLAPI_KEY_CMD_GUI_ITEM_LAST (BRLAPI_KEY_CMD(0) + 149)
#define BRLAPI_KEY_CMD_SAY_LOWER (BRLAPI_KEY_CMD(0) + 150)
#define BRLAPI_KEY_CMD_SAY_HIGHER (BRLAPI_KEY_CMD(0) + 151)
#define BRLAPI_KEY_CMD_SAY_ALL (BRLAPI_KEY_CMD(0) + 152)
#define BRLAPI_KEY_CMD_CONTRACTED (BRLAPI_KEY_CMD(0) + 153)
#define BRLAPI_KEY_CMD_COMPBRL6 (BRLAPI_KEY_CMD(0) + 154)
#define BRLAPI_KEY_CMD_PREFRESET (BRLAPI_KEY_CMD(0) + 155)
#define BRLAPI_KEY_CMD_ASPK_EMP_LINE (BRLAPI_KEY_CMD(0) + 156)
#define BRLAPI_KEY_CMD_SPK_PUNCT_LEVEL (BRLAPI_KEY_CMD(0) + 157)
#define BRLAPI_KEY_CMD_PASTE_ALTMODE (BRLAPI_KEY_CMD(0) + 158)
#define BRLAPI_KEY_CMD_SPEAK_CURR_PWRD (BRLAPI_KEY_CMD(0) + 159)
#define BRLAPI_KEY_CMD_SPEAK_PREV_PWRD (BRLAPI_KEY_CMD(0) + 160)
#define BRLAPI_KEY_CMD_SPEAK_NEXT_PWRD (BRLAPI_KEY_CMD(0) + 161)
#define BRLAPI_KEY_CMD_SPELL_CURR_PWRD (BRLAPI_KEY_CMD(0) + 162)
#define BRLAPI_KEY_CMD_SPELL_CURR_LINE (BRLAPI_KEY_CMD(0) + 163)
#define BRLAPI_KEY_CMD_CLIP_CLEAR (BRLAPI_KEY_CMD(0) + 164)
#define BRLAPI_KEY_CMD_CLIP_SHOW (BRLAPI_KEY_CMD(0) + 165)
#define BRLAPI_KEY_CMD_ROUTE BRLAPI_KEY_CMD(1)
#define BRLAPI_KEY_CMD_CLIP_NEW BRLAPI_KEY_CMD(2)
#define BRLAPI_KEY_CMD_CUTBEGIN BRLAPI_KEY_CMD(2)
#define BRLAPI_KEY_CMD_CLIP_ADD BRLAPI_KEY_CMD(3)
#define BRLAPI_KEY_CMD_CUTAPPEND BRLAPI_KEY_CMD(3)
#define BRLAPI_KEY_CMD_COPY_RECT BRLAPI_KEY_CMD(4)
#define BRLAPI_KEY_CMD_CUTRECT BRLAPI_KEY_CMD(4)
#define BRLAPI_KEY_CMD_COPY_LINE BRLAPI_KEY_CMD(5)
#define BRLAPI_KEY_CMD_CUTLINE BRLAPI_KEY_CMD(5)
#define BRLAPI_KEY_CMD_SWITCHVT BRLAPI_KEY_CMD(6)
#define BRLAPI_KEY_CMD_PRINDENT BRLAPI_KEY_CMD(7)
#define BRLAPI_KEY_CMD_NXINDENT BRLAPI_KEY_CMD(8)
#define BRLAPI_KEY_CMD_DESCCHAR BRLAPI_KEY_CMD(9)
#define BRLAPI_KEY_CMD_SETLEFT BRLAPI_KEY_CMD(10)
#define BRLAPI_KEY_CMD_SETMARK BRLAPI_KEY_CMD(11)
#define BRLAPI_KEY_CMD_GOTOMARK BRLAPI_KEY_CMD(12)
#define BRLAPI_KEY_CMD_GOTOLINE BRLAPI_KEY_CMD(13)
#define BRLAPI_KEY_CMD_PRDIFCHAR BRLAPI_KEY_CMD(14)
#define BRLAPI_KEY_CMD_NXDIFCHAR BRLAPI_KEY_CMD(15)
#define BRLAPI_KEY_CMD_CLIP_COPY BRLAPI_KEY_CMD(16)
#define BRLAPI_KEY_CMD_COPYCHARS BRLAPI_KEY_CMD(16)
#define BRLAPI_KEY_CMD_CLIP_APPEND BRLAPI_KEY_CMD(17)
#define BRLAPI_KEY_CMD_APNDCHARS BRLAPI_KEY_CMD(17)
#define BRLAPI_KEY_CMD_PASTE_HISTORY BRLAPI_KEY_CMD(18)
#define BRLAPI_KEY_CMD_SET_TEXT_TABLE BRLAPI_KEY_CMD(19)
#define BRLAPI_KEY_CMD_SET_ATTRIBUTES_TABLE BRLAPI_KEY_CMD(20)
#define BRLAPI_KEY_CMD_SET_CONTRACTION_TABLE BRLAPI_KEY_CMD(21)
#define BRLAPI_KEY_CMD_SET_KEYBOARD_TABLE BRLAPI_KEY_CMD(22)
#define BRLAPI_KEY_CMD_SET_LANGUAGE_PROFILE BRLAPI_KEY_CMD(23)
#define BRLAPI_KEY_CMD_ROUTE_LINE BRLAPI_KEY_CMD(24)
#define BRLAPI_KEY_CMD_REFRESH_LINE BRLAPI_KEY_CMD(25)
#define BRLAPI_KEY_CMD_TXTSEL_START BRLAPI_KEY_CMD(26)
#define BRLAPI_KEY_CMD_TXTSEL_SET BRLAPI_KEY_CMD(27)
#define BRLAPI_KEY_CMD_ROUTE_SPEECH BRLAPI_KEY_CMD(28)
#define BRLAPI_KEY_CMD_PASTE_HISTORY_ALTMODE BRLAPI_KEY_CMD(29)
#define BRLAPI_KEY_CMD_SELECTVT BRLAPI_KEY_CMD(30)
#define BRLAPI_KEY_CMD_ALERT BRLAPI_KEY_CMD(31)
#define BRLAPI_KEY_CMD_PASSDOTS BRLAPI_KEY_CMD(34)
#define BRLAPI_KEY_CMD_PASSAT BRLAPI_KEY_CMD(35)
#define BRLAPI_KEY_CMD_PASSXT BRLAPI_KEY_CMD(36)
#define BRLAPI_KEY_CMD_PASSPS2 BRLAPI_KEY_CMD(37)
#define BRLAPI_KEY_CMD_CONTEXT BRLAPI_KEY_CMD(38)
#define BRLAPI_KEY_CMD_TOUCH_AT BRLAPI_KEY_CMD(39)
#define BRLAPI_KEY_CMD_MACRO BRLAPI_KEY_CMD(40)
#define BRLAPI_KEY_CMD_HOSTCMD BRLAPI_KEY_CMD(41)
#define BRLAPI_KEY_CMD_COLOR BRLAPI_KEY_CMD(42)
#define BRLAPI_KEY_CMD_COPY_SMART_NEW BRLAPI_KEY_CMD(43)
#define BRLAPI_KEY_CMD_COPY_SMART_ADD BRLAPI_KEY_CMD(44)
#define BRLAPI_KEY_FLG_TOGGLE_ON BRLAPI_KEY_FLG(0X0100)
#define BRLAPI_KEY_FLG_TOGGLE_OFF BRLAPI_KEY_FLG(0X0200)
#define BRLAPI_KEY_FLG_TOGGLE_MASK (BRLAPI_KEY_FLG_TOGGLE_ON | BRLAPI_KEY_FLG_TOGGLE_OFF)
#define BRLAPI_KEY_FLG_MOTION_ROUTE BRLAPI_KEY_FLG(0X0400)
#define BRLAPI_KEY_FLG_MOTION_SCALED BRLAPI_KEY_FLG(0X0800)
#define BRLAPI_KEY_FLG_MOTION_TOLEFT BRLAPI_KEY_FLG(0X1000)
#define BRLAPI_KEY_FLG_SHIFT BRLAPI_KEY_FLG(0X01)
#define BRLAPI_KEY_FLG_UPPER BRLAPI_KEY_FLG(0X02)
#define BRLAPI_KEY_FLG_CONTROL BRLAPI_KEY_FLG(0X04)
#define BRLAPI_KEY_FLG_META BRLAPI_KEY_FLG(0X08)
#define BRLAPI_KEY_FLG_ALTGR BRLAPI_KEY_FLG(0X10)
#define BRLAPI_KEY_FLG_GUI BRLAPI_KEY_FLG(0X20)
#define BRLAPI_KEY_FLG_ESCAPED BRLAPI_KEY_FLG(0X40)
#define BRLAPI_KEY_FLG_CAPSLOCK BRLAPI_KEY_FLG(0X80)
#define BRLAPI_KEY_FLG_KBD_RELEASE BRLAPI_KEY_FLG(0X0100)
#define BRLAPI_KEY_FLG_KBD_EMUL0 BRLAPI_KEY_FLG(0X0200)
#define BRLAPI_KEY_FLG_KBD_EMUL1 BRLAPI_KEY_FLG(0X0400)
#define BRLAPI_DOT1 1
#define BRLAPI_DOT2 2
#define BRLAPI_DOT3 4
#define BRLAPI_DOT4 8
#define BRLAPI_DOT5 16
#define BRLAPI_DOT6 32
#define BRLAPI_DOT7 64
#define BRLAPI_DOT8 128
#define BRLAPI_DOTC 256
#define BRLAPI_DOTS(dot1, dot2, dot3, dot4, dot5, dot6, dot7, dot8)
#define BRLAPI_DOT_CHORD 256</code></pre><h2>Detailed Description</h2>
<p>Key codes are unsigned 64 bit integers. This 64-bit space is split into 3 parts:</p>

<ul> <li>bits 63-32 (BRLAPI_KEY_FLAGS_MASK), flags: bits 39-32 are standard X modifiers (shift, control, meta, ...). Other flags are used for some commands, see documentation of BRLAPI_KEY_FLG_* for their respective uses.</li> <li>bits 31-29 (BRLAPI_KEY_TYPE_MASK), key type: either BRLAPI_KEY_TYPE_CMD for braille commands, or BRLAPI_KEY_TYPE_SYM for standard X keysyms.</li> <li>bits 28-0 (BRLAPI_KEY_CODE_MASK), key code: for braille commands, see BRLAPI_KEY_CMD_* ; for standard X keysyms, this is the keysym value, see X11 documentation, a complete list is probably available on your system in /usr/include/X11/keysymdef.h</li>
</ul>
<p>The second and third part are thus mandatory to tell the type of keycode and the value of the keycode, and the first part contains optional flags.</p>

<p>The third part is itself split into two parts: a command number and a command value. The relative sizes of these parts vary according to the key type.</p>

<p>For a braille command, bits 28-16 (BRLAPI_KEY_CMD_BLK_MASK) hold the braille command number, while bits 15-0 (BRLAPI_KEY_CMD_ARG_MASK) hold the command value.</p>

<p>The <b>brlapi_expandKeyCode()</b> function may be used for splitting key codes into these parts.</p>

<p>For a X keysym, if it is a unicode keysym (0x1uvwxyz), then the command number part is 0x1000000 and the value part is 0xuvwxyz. Else, the command part is held by bits 28-8 and the value part is held by bits 7-0. This permits to easily handle usual cases like 0x00xy (latin1), 0x01xy (latin2), XK_Backspace (0xff08, backspace), XK_Tab (0xff09, tab), ...</p>

<p>For instance, if key == 0x0000000020010008,</p>
<ul> <li>(key &amp; BRLAPI_KEY_TYPE_MASK) == BRLAPI_KEY_TYPE_CMD, so it's a braille command</li> <li>(key &amp; BRLAPI_KEY_CMD_BLK_MASK) == BRLAPI_KEY_CMD_ROUTE, so it's the braille route command.</li> <li>(key &amp; BRLAPI_KEY_CMD_ARG_MASK) == 8, so the highlighted cell is the 9th one (cells are numbered from 0)</li> <li>(key &amp; BRLAPI_KEY_FLAGS_MASK) == 0, so no modifier key was pressed during the command, and no particular flag applies to the command.</li>
</ul>
<p>if key == 0x000000010000FF09,</p>
<ul> <li>(key &amp; BRLAPI_KEY_TYPE_MASK) == BRLAPI_KEY_TYPE_SYM, so it's a keysym</li> <li>(key &amp; BRLAPI_KEY_CODE_MASK) == XK_Tab, so it's the tab key. BRLAPI_KEY_SYM_TAB can also be used here, as well as a few other BRLAPI_KEY_SYM_* constants which are provided to avoid having to include X11/keysymdef.h</li> <li>(key &amp; BRLAPI_KEY_FLAGS_MASK) == BRLAPI_KEY_FLG_SHIFT, so the shift modifier was pressed during the command.</li>
</ul>
<p>in the X11 standard some keysyms are directly unicode, for instance if key == 0x0000000001001EA0,</p>
<ul> <li>(key &amp; BRLAPI_KEY_TYPE_MASK) == BRLAPI_KEY_TYPE_SYM, so it's a keysym</li> <li>(key &amp; BRLAPI_KEY_SYM_UNICODE) != 0 so it's a unicode keysym, whose value is key &amp; (BRLAPI_KEY_SYM_UNICODE-1). Of course, one can also consider (key &amp; BRLAPI_KEY_CODE_MASK) == XK_Abelowdot</li> <li>(key &amp; BRLAPI_KEY_FLAGS_MASK) == 0, so no modifier key was pressed during the command, and no particular flag applies to the command.</li>
</ul>
<p><b>brlapi_ignoreKeyRanges()</b> and <b>brlapi_acceptKeyRanges()</b> manipulate keycode ranges. They are composed of 2 keycodes: the &quot;first&quot; and the &quot;last&quot; boundaries. The range expressed by these two keycodes is the set of keycodes whose lower part (bits 31-0) is between the lower part of the &quot;first&quot; keycode and the &quot;last&quot; keycode (inclusive), and whose high part (bits 63-32), the flags, contains at least the flags of the &quot;first&quot; keycode, and at most the flags of the &quot;last&quot; keycode. Setting the &quot;first&quot; and &quot;last&quot; keycode to the same value express only one keycode, for instance. Setting the first and last keycode to the same command code but setting no flags in the &quot;first&quot; keycode and setting one flag in the &quot;last&quot; keycode expresses only two keycode, with the same lower part and no flags set except possibly the flag that is set in the &quot;last&quot; keycode. Setting one flag i in the &quot;first&quot; keycode and setting the same flag plus another flag j in the &quot;last&quot; keycode expresses that the keycodes in the range have flag i set and possibly flag j set, but no other flag.</p> <h2>Macro Definition Documentation</h2> <h3>#define BRLAPI_DOT1 1</h3>
<p>upper-left dot of standard braille cell</p> <h3>#define BRLAPI_DOT2 2</h3>
<p>middle-left dot of standard braille cell</p> <h3>#define BRLAPI_DOT3 4</h3>
<p>lower-left dot of standard braille cell</p> <h3>#define BRLAPI_DOT4 8</h3>
<p>upper-right dot of standard braille cell</p> <h3>#define BRLAPI_DOT5 16</h3>
<p>middle-right dot of standard braille cell</p> <h3>#define BRLAPI_DOT6 32</h3>
<p>lower-right dot of standard braille cell</p> <h3>#define BRLAPI_DOT7 64</h3>
<p>lower-left dot of computer braille cell</p> <h3>#define BRLAPI_DOT8 128</h3>
<p>lower-right dot of computer braille cell</p> <h3>#define BRLAPI_DOT_CHORD 256</h3>
<p>space key</p> <h3>#define BRLAPI_DOTC 256</h3>
<p>chord (space bar on braille keyboard)</p> <h3>#define BRLAPI_DOTS( dot1, dot2, dot3, dot4, dot5, dot6, dot7, dot8)</h3>
<p><b>Value:</b></p>
<pre>  (\
  ((dot1)? BRLAPI_DOT1: 0) | \
  ((dot2)? BRLAPI_DOT2: 0) | \
  ((dot3)? BRLAPI_DOT3: 0) | \
  ((dot4)? BRLAPI_DOT4: 0) | \
  ((dot5)? BRLAPI_DOT5: 0) | \
  ((dot6)? BRLAPI_DOT6: 0) | \
  ((dot7)? BRLAPI_DOT7: 0) | \
  ((dot8)? BRLAPI_DOT8: 0) \
)</pre>

<p>Helper macro to easily produce braille patterns</p> <h3>#define BRLAPI_DRV_KEY_GROUP( code)</h3>
<p><b>Value:</b></p>
<pre>(((code) &amp; BRLAPI_DRV_KEY_GROUP_MASK) &gt;&gt; BRLAPI_DRV_KEY_GROUP_SHIFT)</pre>

<p>Get key group of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_DRV_KEY_GROUP_MASK 0XFF00</h3>
<p>Mask for key group of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_DRV_KEY_GROUP_SHIFT 8</h3>
<p>Shift for key group of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_DRV_KEY_NUMBER( code)</h3>
<p><b>Value:</b></p>
<pre>(((code) &amp; BRLAPI_DRV_KEY_NUMBER_MASK) &gt;&gt; BRLAPI_DRV_KEY_NUMBER_SHIFT)</pre>

<p>Get key number of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_DRV_KEY_NUMBER_ANY 0XFF</h3>
<p>Key number representing any key in the group</p> <h3>#define BRLAPI_DRV_KEY_NUMBER_MASK 0XFF</h3>
<p>Mask for key number of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_DRV_KEY_NUMBER_SHIFT 0</h3>
<p>Shift for key number of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_DRV_KEY_PRESS <b>BRLAPI_KEYCODE_C</b>(0X8000000000000000)</h3>
<p>When <b>brlapi_enterTtyMode()</b> or brlapi_entg$erTtyModeWithPath() is called with a driver name, <b>brlapi_readKey()</b> and <b>brlapi_readKeyWithTimeout()</b> will return driver-specific key codes. From most- to least-significant, their eight bytes are: F 0 0 0 0 0 G N. F is a byte that contains flag bits which are common for all drivers. BRLAPI_DRV_KEY_PRESS, which indicates that it's a key press (as opposed to a release) event, is the only currently defined flag. The other flag bits are always 0. G is the key's group, and N is the key's number within that group. Flag for a driver-specific keycode press (not set means a release)</p> <h3>#define BRLAPI_DRV_KEY_VALUE_MASK (<b>BRLAPI_DRV_KEY_GROUP_MASK</b> | <b>BRLAPI_DRV_KEY_NUMBER_MASK</b>)</h3>
<p>Mask for key value (group and number) of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_KEY_CMD( v)</h3>
<p><b>Value:</b></p>
<pre>((v) &lt;&lt; BRLAPI_KEY_CMD_BLK_SHIFT)</pre>

 <h3>#define BRLAPI_KEY_CMD_ALERT <b>BRLAPI_KEY_CMD</b>(31)</h3>
<p>render an alert</p> <h3>#define BRLAPI_KEY_CMD_ALTGR (<b>BRLAPI_KEY_CMD</b>(0) + 112)</h3>
<p>cycle the AltGr (Right Alt) sticky input modifier (next, on, off)</p> <h3>#define BRLAPI_KEY_CMD_APNDCHARS <b>BRLAPI_KEY_CMD</b>(17)</h3>
<p>deprecated definition of CLIP_APPEND - append characters to clipboard</p> <h3>#define BRLAPI_KEY_CMD_ARG_MASK UINT64_C(0X0000FFFF)</h3>
<p>Mask for braille command value</p> <h3>#define BRLAPI_KEY_CMD_ARG_SHIFT 0</h3>
<p>Shift for braille command value</p> <h3>#define BRLAPI_KEY_CMD_ASPK_CMP_WORDS (<b>BRLAPI_KEY_CMD</b>(0) + 88)</h3>
<p>set autospeak completed words on/off</p> <h3>#define BRLAPI_KEY_CMD_ASPK_DEL_CHARS (<b>BRLAPI_KEY_CMD</b>(0) + 86)</h3>
<p>set autospeak deleted characters on/off</p> <h3>#define BRLAPI_KEY_CMD_ASPK_EMP_LINE (<b>BRLAPI_KEY_CMD</b>(0) + 156)</h3>
<p>set autospeak empty line on/off</p> <h3>#define BRLAPI_KEY_CMD_ASPK_INDENT (<b>BRLAPI_KEY_CMD</b>(0) + 126)</h3>
<p>set autospeak indent of current line on/off</p> <h3>#define BRLAPI_KEY_CMD_ASPK_INS_CHARS (<b>BRLAPI_KEY_CMD</b>(0) + 85)</h3>
<p>set autospeak inserted characters on/off</p> <h3>#define BRLAPI_KEY_CMD_ASPK_REP_CHARS (<b>BRLAPI_KEY_CMD</b>(0) + 87)</h3>
<p>set autospeak replaced characters on/off</p> <h3>#define BRLAPI_KEY_CMD_ASPK_SEL_CHAR (<b>BRLAPI_KEY_CMD</b>(0) + 84)</h3>
<p>set autospeak selected character on/off</p> <h3>#define BRLAPI_KEY_CMD_ASPK_SEL_LINE (<b>BRLAPI_KEY_CMD</b>(0) + 83)</h3>
<p>set autospeak selected line on/off</p> <h3>#define BRLAPI_KEY_CMD_ATTRBLINK (<b>BRLAPI_KEY_CMD</b>(0) + 44)</h3>
<p>set attribute blinking on/off</p> <h3>#define BRLAPI_KEY_CMD_ATTRDN (<b>BRLAPI_KEY_CMD</b>(0) + 8)</h3>
<p>go down to nearest line with different highlighting</p> <h3>#define BRLAPI_KEY_CMD_ATTRUP (<b>BRLAPI_KEY_CMD</b>(0) + 7)</h3>
<p>go up to nearest line with different highlighting</p> <h3>#define BRLAPI_KEY_CMD_ATTRVIS (<b>BRLAPI_KEY_CMD</b>(0) + 43)</h3>
<p>set attribute underlining on/off</p> <h3>#define BRLAPI_KEY_CMD_AUTOREPEAT (<b>BRLAPI_KEY_CMD</b>(0) + 47)</h3>
<p>set autorepeat on/off</p> <h3>#define BRLAPI_KEY_CMD_AUTOSPEAK (<b>BRLAPI_KEY_CMD</b>(0) + 48)</h3>
<p>set autospeak on/off</p> <h3>#define BRLAPI_KEY_CMD_BACK (<b>BRLAPI_KEY_CMD</b>(0) + 30)</h3>
<p>go back after cursor tracking</p> <h3>#define BRLAPI_KEY_CMD_BLK_MASK UINT64_C(0X1FFF0000)</h3>
<p>Mask for braille command type</p> <h3>#define BRLAPI_KEY_CMD_BLK_SHIFT 16</h3>
<p>Shift for braille command type</p> <h3>#define BRLAPI_KEY_CMD_BOT (<b>BRLAPI_KEY_CMD</b>(0) + 10)</h3>
<p>go to bottom line</p> <h3>#define BRLAPI_KEY_CMD_BOT_LEFT (<b>BRLAPI_KEY_CMD</b>(0) + 12)</h3>
<p>go to beginning of bottom line</p> <h3>#define BRLAPI_KEY_CMD_BRL_START (<b>BRLAPI_KEY_CMD</b>(0) + 115)</h3>
<p>start the braille driver</p> <h3>#define BRLAPI_KEY_CMD_BRL_STOP (<b>BRLAPI_KEY_CMD</b>(0) + 114)</h3>
<p>stop the braille driver</p> <h3>#define BRLAPI_KEY_CMD_BRLKBD (<b>BRLAPI_KEY_CMD</b>(0) + 110)</h3>
<p>set braille keyboard enabled/disabled</p> <h3>#define BRLAPI_KEY_CMD_BRLUCDOTS (<b>BRLAPI_KEY_CMD</b>(0) + 109)</h3>
<p>set braille typing mode dots/text</p> <h3>#define BRLAPI_KEY_CMD_CAPBLINK (<b>BRLAPI_KEY_CMD</b>(0) + 45)</h3>
<p>set capital letter blinking on/off</p> <h3>#define BRLAPI_KEY_CMD_CHRLT (<b>BRLAPI_KEY_CMD</b>(0) + 19)</h3>
<p>go left one character</p> <h3>#define BRLAPI_KEY_CMD_CHRRT (<b>BRLAPI_KEY_CMD</b>(0) + 20)</h3>
<p>go right one character</p> <h3>#define BRLAPI_KEY_CMD_CLIP_ADD <b>BRLAPI_KEY_CMD</b>(3)</h3>
<p>append to clipboard from character</p> <h3>#define BRLAPI_KEY_CMD_CLIP_APPEND <b>BRLAPI_KEY_CMD</b>(17)</h3>
<p>append characters to clipboard</p> <h3>#define BRLAPI_KEY_CMD_CLIP_CLEAR (<b>BRLAPI_KEY_CMD</b>(0) + 164)</h3>
<p>clear the clipboard</p> <h3>#define BRLAPI_KEY_CMD_CLIP_COPY <b>BRLAPI_KEY_CMD</b>(16)</h3>
<p>copy characters to clipboard</p> <h3>#define BRLAPI_KEY_CMD_CLIP_NEW <b>BRLAPI_KEY_CMD</b>(2)</h3>
<p>start new clipboard at character</p> <h3>#define BRLAPI_KEY_CMD_CLIP_RESTORE (<b>BRLAPI_KEY_CMD</b>(0) + 108)</h3>
<p>restore clipboard from disk</p> <h3>#define BRLAPI_KEY_CMD_CLIP_SAVE (<b>BRLAPI_KEY_CMD</b>(0) + 107)</h3>
<p>save clipboard to disk</p> <h3>#define BRLAPI_KEY_CMD_CLIP_SHOW (<b>BRLAPI_KEY_CMD</b>(0) + 165)</h3>
<p>show current clipboard content</p> <h3>#define BRLAPI_KEY_CMD_COLOR <b>BRLAPI_KEY_CMD</b>(42)</h3>
<p>describe color of character</p> <h3>#define BRLAPI_KEY_CMD_COMPBRL6 (<b>BRLAPI_KEY_CMD</b>(0) + 154)</h3>
<p>set six/eight dot computer braille</p> <h3>#define BRLAPI_KEY_CMD_CONTEXT <b>BRLAPI_KEY_CMD</b>(38)</h3>
<p>switch to command context</p> <h3>#define BRLAPI_KEY_CMD_CONTRACTED (<b>BRLAPI_KEY_CMD</b>(0) + 153)</h3>
<p>set contracted/computer braille</p> <h3>#define BRLAPI_KEY_CMD_CONTROL (<b>BRLAPI_KEY_CMD</b>(0) + 79)</h3>
<p>cycle the Control sticky input modifier (next, on, off)</p> <h3>#define BRLAPI_KEY_CMD_COPY_LINE <b>BRLAPI_KEY_CMD</b>(5)</h3>
<p>linear copy to character</p> <h3>#define BRLAPI_KEY_CMD_COPY_RECT <b>BRLAPI_KEY_CMD</b>(4)</h3>
<p>rectangular copy to character</p> <h3>#define BRLAPI_KEY_CMD_COPY_SMART_ADD <b>BRLAPI_KEY_CMD</b>(44)</h3>
<p>append to clipboard with smart copy (URL, email, etc) at character</p> <h3>#define BRLAPI_KEY_CMD_COPY_SMART_NEW <b>BRLAPI_KEY_CMD</b>(43)</h3>
<p>start new clipboard with smart copy (URL, email, etc) at character</p> <h3>#define BRLAPI_KEY_CMD_COPYCHARS <b>BRLAPI_KEY_CMD</b>(16)</h3>
<p>deprecated definition of CLIP_COPY - copy characters to clipboard</p> <h3>#define BRLAPI_KEY_CMD_CSRBLINK (<b>BRLAPI_KEY_CMD</b>(0) + 42)</h3>
<p>set screen cursor blinking on/off</p> <h3>#define BRLAPI_KEY_CMD_CSRHIDE (<b>BRLAPI_KEY_CMD</b>(0) + 39)</h3>
<p>set hidden screen cursor on/off</p> <h3>#define BRLAPI_KEY_CMD_CSRJMP_VERT (<b>BRLAPI_KEY_CMD</b>(0) + 72)</h3>
<p>bring screen cursor to current line</p> <h3>#define BRLAPI_KEY_CMD_CSRSIZE (<b>BRLAPI_KEY_CMD</b>(0) + 41)</h3>
<p>set screen cursor style block/underline</p> <h3>#define BRLAPI_KEY_CMD_CSRTRK (<b>BRLAPI_KEY_CMD</b>(0) + 40)</h3>
<p>set track screen cursor on/off</p> <h3>#define BRLAPI_KEY_CMD_CSRVIS (<b>BRLAPI_KEY_CMD</b>(0) + 38)</h3>
<p>set screen cursor visibility on/off</p> <h3>#define BRLAPI_KEY_CMD_CUTAPPEND <b>BRLAPI_KEY_CMD</b>(3)</h3>
<p>deprecated definition of CLIP_ADD - append to clipboard from character</p> <h3>#define BRLAPI_KEY_CMD_CUTBEGIN <b>BRLAPI_KEY_CMD</b>(2)</h3>
<p>deprecated definition of CLIP_NEW - start new clipboard at character</p> <h3>#define BRLAPI_KEY_CMD_CUTLINE <b>BRLAPI_KEY_CMD</b>(5)</h3>
<p>deprecated definition of COPY_LINE - linear copy to character</p> <h3>#define BRLAPI_KEY_CMD_CUTRECT <b>BRLAPI_KEY_CMD</b>(4)</h3>
<p>deprecated definition of COPY_RECT - rectangular copy to character</p> <h3>#define BRLAPI_KEY_CMD_DESC_CURR_CHAR (<b>BRLAPI_KEY_CMD</b>(0) + 102)</h3>
<p>describe current character</p> <h3>#define BRLAPI_KEY_CMD_DESCCHAR <b>BRLAPI_KEY_CMD</b>(9)</h3>
<p>describe character</p> <h3>#define BRLAPI_KEY_CMD_DISPMD (<b>BRLAPI_KEY_CMD</b>(0) + 33)</h3>
<p>set display mode attributes/text</p> <h3>#define BRLAPI_KEY_CMD_FREEZE (<b>BRLAPI_KEY_CMD</b>(0) + 32)</h3>
<p>set screen image frozen/live</p> <h3>#define BRLAPI_KEY_CMD_FWINLT (<b>BRLAPI_KEY_CMD</b>(0) + 23)</h3>
<p>go backward one braille window</p> <h3>#define BRLAPI_KEY_CMD_FWINLTSKIP (<b>BRLAPI_KEY_CMD</b>(0) + 25)</h3>
<p>go backward skipping blank braille windows</p> <h3>#define BRLAPI_KEY_CMD_FWINRT (<b>BRLAPI_KEY_CMD</b>(0) + 24)</h3>
<p>go forward one braille window</p> <h3>#define BRLAPI_KEY_CMD_FWINRTSKIP (<b>BRLAPI_KEY_CMD</b>(0) + 26)</h3>
<p>go forward skipping blank braille windows</p> <h3>#define BRLAPI_KEY_CMD_GOTOLINE <b>BRLAPI_KEY_CMD</b>(13)</h3>
<p>go to selected line</p> <h3>#define BRLAPI_KEY_CMD_GOTOMARK <b>BRLAPI_KEY_CMD</b>(12)</h3>
<p>go to remembered braille window position</p> <h3>#define BRLAPI_KEY_CMD_GUI (<b>BRLAPI_KEY_CMD</b>(0) + 113)</h3>
<p>cycle the GUI (Windows) sticky input modifier (next, on, off)</p> <h3>#define BRLAPI_KEY_CMD_GUI_APP_ALERTS (<b>BRLAPI_KEY_CMD</b>(0) + 142)</h3>
<p>open the application alerts window</p> <h3>#define BRLAPI_KEY_CMD_GUI_APP_LIST (<b>BRLAPI_KEY_CMD</b>(0) + 140)</h3>
<p>open the application list window</p> <h3>#define BRLAPI_KEY_CMD_GUI_APP_MENU (<b>BRLAPI_KEY_CMD</b>(0) + 141)</h3>
<p>open the application-specific menu</p> <h3>#define BRLAPI_KEY_CMD_GUI_AREA_ACTV (<b>BRLAPI_KEY_CMD</b>(0) + 143)</h3>
<p>return to the active screen area</p> <h3>#define BRLAPI_KEY_CMD_GUI_AREA_NEXT (<b>BRLAPI_KEY_CMD</b>(0) + 145)</h3>
<p>switch to the next screen area</p> <h3>#define BRLAPI_KEY_CMD_GUI_AREA_PREV (<b>BRLAPI_KEY_CMD</b>(0) + 144)</h3>
<p>switch to the previous screen area</p> <h3>#define BRLAPI_KEY_CMD_GUI_BACK (<b>BRLAPI_KEY_CMD</b>(0) + 137)</h3>
<p>go back to the previous screen</p> <h3>#define BRLAPI_KEY_CMD_GUI_BRL_ACTIONS (<b>BRLAPI_KEY_CMD</b>(0) + 135)</h3>
<p>open the braille actions window</p> <h3>#define BRLAPI_KEY_CMD_GUI_DEV_OPTIONS (<b>BRLAPI_KEY_CMD</b>(0) + 139)</h3>
<p>open the device options window</p> <h3>#define BRLAPI_KEY_CMD_GUI_DEV_SETTINGS (<b>BRLAPI_KEY_CMD</b>(0) + 138)</h3>
<p>open the device settings window</p> <h3>#define BRLAPI_KEY_CMD_GUI_HOME (<b>BRLAPI_KEY_CMD</b>(0) + 136)</h3>
<p>go to the home screen</p> <h3>#define BRLAPI_KEY_CMD_GUI_ITEM_FRST (<b>BRLAPI_KEY_CMD</b>(0) + 146)</h3>
<p>move to the first item in the screen area</p> <h3>#define BRLAPI_KEY_CMD_GUI_ITEM_LAST (<b>BRLAPI_KEY_CMD</b>(0) + 149)</h3>
<p>move to the last item in the screen area</p> <h3>#define BRLAPI_KEY_CMD_GUI_ITEM_NEXT (<b>BRLAPI_KEY_CMD</b>(0) + 148)</h3>
<p>move to the next item in the screen area</p> <h3>#define BRLAPI_KEY_CMD_GUI_ITEM_PREV (<b>BRLAPI_KEY_CMD</b>(0) + 147)</h3>
<p>move to the previous item in the screen area</p> <h3>#define BRLAPI_KEY_CMD_GUI_TITLE (<b>BRLAPI_KEY_CMD</b>(0) + 134)</h3>
<p>show the window title</p> <h3>#define BRLAPI_KEY_CMD_HELP (<b>BRLAPI_KEY_CMD</b>(0) + 49)</h3>
<p>enter/leave help display</p> <h3>#define BRLAPI_KEY_CMD_HOME (<b>BRLAPI_KEY_CMD</b>(0) + 29)</h3>
<p>go to screen cursor</p> <h3>#define BRLAPI_KEY_CMD_HOST_COPY (<b>BRLAPI_KEY_CMD</b>(0) + 131)</h3>
<p>copy selected text to host clipboard</p> <h3>#define BRLAPI_KEY_CMD_HOST_CUT (<b>BRLAPI_KEY_CMD</b>(0) + 132)</h3>
<p>cut selected text to host clipboard</p> <h3>#define BRLAPI_KEY_CMD_HOST_PASTE (<b>BRLAPI_KEY_CMD</b>(0) + 133)</h3>
<p>insert the host clipboard text before the screen cursor</p> <h3>#define BRLAPI_KEY_CMD_HOSTCMD <b>BRLAPI_KEY_CMD</b>(41)</h3>
<p>run host command</p> <h3>#define BRLAPI_KEY_CMD_HWINLT (<b>BRLAPI_KEY_CMD</b>(0) + 21)</h3>
<p>go left half a braille window</p> <h3>#define BRLAPI_KEY_CMD_HWINRT (<b>BRLAPI_KEY_CMD</b>(0) + 22)</h3>
<p>go right half a braille window</p> <h3>#define BRLAPI_KEY_CMD_INDICATORS (<b>BRLAPI_KEY_CMD</b>(0) + 128)</h3>
<p>show various device status indicators</p> <h3>#define BRLAPI_KEY_CMD_INFO (<b>BRLAPI_KEY_CMD</b>(0) + 50)</h3>
<p>enter/leave status display</p> <h3>#define BRLAPI_KEY_CMD_LEARN (<b>BRLAPI_KEY_CMD</b>(0) + 51)</h3>
<p>enter/leave command learn mode</p> <h3>#define BRLAPI_KEY_CMD_LNBEG (<b>BRLAPI_KEY_CMD</b>(0) + 27)</h3>
<p>go to beginning of line</p> <h3>#define BRLAPI_KEY_CMD_LNDN (<b>BRLAPI_KEY_CMD</b>(0) + 2)</h3>
<p>go down one line</p> <h3>#define BRLAPI_KEY_CMD_LNEND (<b>BRLAPI_KEY_CMD</b>(0) + 28)</h3>
<p>go to end of line</p> <h3>#define BRLAPI_KEY_CMD_LNUP (<b>BRLAPI_KEY_CMD</b>(0) + 1)</h3>
<p>go up one line</p> <h3>#define BRLAPI_KEY_CMD_MACRO <b>BRLAPI_KEY_CMD</b>(40)</h3>
<p>execute command macro</p> <h3>#define BRLAPI_KEY_CMD_MENU_FIRST_ITEM (<b>BRLAPI_KEY_CMD</b>(0) + 55)</h3>
<p>go up to first item</p> <h3>#define BRLAPI_KEY_CMD_MENU_LAST_ITEM (<b>BRLAPI_KEY_CMD</b>(0) + 56)</h3>
<p>go down to last item</p> <h3>#define BRLAPI_KEY_CMD_MENU_NEXT_ITEM (<b>BRLAPI_KEY_CMD</b>(0) + 58)</h3>
<p>go down to next item</p> <h3>#define BRLAPI_KEY_CMD_MENU_NEXT_SETTING (<b>BRLAPI_KEY_CMD</b>(0) + 60)</h3>
<p>select next choice</p> <h3>#define BRLAPI_KEY_CMD_MENU_PREV_ITEM (<b>BRLAPI_KEY_CMD</b>(0) + 57)</h3>
<p>go up to previous item</p> <h3>#define BRLAPI_KEY_CMD_MENU_PREV_LEVEL (<b>BRLAPI_KEY_CMD</b>(0) + 82)</h3>
<p>go to previous menu level</p> <h3>#define BRLAPI_KEY_CMD_MENU_PREV_SETTING (<b>BRLAPI_KEY_CMD</b>(0) + 59)</h3>
<p>select previous choice</p> <h3>#define BRLAPI_KEY_CMD_META (<b>BRLAPI_KEY_CMD</b>(0) + 80)</h3>
<p>cycle the Meta (Left Alt) sticky input modifier (next, on, off)</p> <h3>#define BRLAPI_KEY_CMD_MUTE (<b>BRLAPI_KEY_CMD</b>(0) + 61)</h3>
<p>stop speaking</p> <h3>#define BRLAPI_KEY_CMD_NOOP (<b>BRLAPI_KEY_CMD</b>(0) + 0)</h3>
<p>do nothing</p> <h3>#define BRLAPI_KEY_CMD_NXDIFCHAR <b>BRLAPI_KEY_CMD</b>(15)</h3>
<p>go down to nearest line with different character</p> <h3>#define BRLAPI_KEY_CMD_NXDIFLN (<b>BRLAPI_KEY_CMD</b>(0) + 6)</h3>
<p>go down to nearest line with different content</p> <h3>#define BRLAPI_KEY_CMD_NXINDENT <b>BRLAPI_KEY_CMD</b>(8)</h3>
<p>go down to nearest line with less indent than character</p> <h3>#define BRLAPI_KEY_CMD_NXNBWIN (<b>BRLAPI_KEY_CMD</b>(0) + 123)</h3>
<p>go forward to nearest non-blank braille window</p> <h3>#define BRLAPI_KEY_CMD_NXPGRPH (<b>BRLAPI_KEY_CMD</b>(0) + 14)</h3>
<p>go down to first line of next paragraph</p> <h3>#define BRLAPI_KEY_CMD_NXPROMPT (<b>BRLAPI_KEY_CMD</b>(0) + 16)</h3>
<p>go down to next command prompt</p> <h3>#define BRLAPI_KEY_CMD_NXSEARCH (<b>BRLAPI_KEY_CMD</b>(0) + 18)</h3>
<p>search forward for clipboard text</p> <h3>#define BRLAPI_KEY_CMD_OFFLINE (<b>BRLAPI_KEY_CMD</b>(0) + 76)</h3>
<p>braille display temporarily unavailable</p> <h3>#define BRLAPI_KEY_CMD_PASSAT <b>BRLAPI_KEY_CMD</b>(35)</h3>
<p>AT (set 2) keyboard scan code</p> <h3>#define BRLAPI_KEY_CMD_PASSDOTS <b>BRLAPI_KEY_CMD</b>(34)</h3>
<p>type braille dots</p> <h3>#define BRLAPI_KEY_CMD_PASSPS2 <b>BRLAPI_KEY_CMD</b>(37)</h3>
<p>PS/2 (set 3) keyboard scan code</p> <h3>#define BRLAPI_KEY_CMD_PASSXT <b>BRLAPI_KEY_CMD</b>(36)</h3>
<p>XT (set 1) keyboard scan code</p> <h3>#define BRLAPI_KEY_CMD_PASTE (<b>BRLAPI_KEY_CMD</b>(0) + 73)</h3>
<p>insert the clipboard content before the screen cursor</p> <h3>#define BRLAPI_KEY_CMD_PASTE_ALTMODE (<b>BRLAPI_KEY_CMD</b>(0) + 158)</h3>
<p>insert the clipboard content before the screen cursor using the alternate paste mode</p> <h3>#define BRLAPI_KEY_CMD_PASTE_HISTORY <b>BRLAPI_KEY_CMD</b>(18)</h3>
<p>insert a clipboard history entry before the screen cursor</p> <h3>#define BRLAPI_KEY_CMD_PASTE_HISTORY_ALTMODE <b>BRLAPI_KEY_CMD</b>(29)</h3>
<p>insert a clipboard history entry before the screen cursor using the alternate paste mode</p> <h3>#define BRLAPI_KEY_CMD_PRDIFCHAR <b>BRLAPI_KEY_CMD</b>(14)</h3>
<p>go up to nearest line with different character</p> <h3>#define BRLAPI_KEY_CMD_PRDIFLN (<b>BRLAPI_KEY_CMD</b>(0) + 5)</h3>
<p>go up to nearest line with different content</p> <h3>#define BRLAPI_KEY_CMD_PREFLOAD (<b>BRLAPI_KEY_CMD</b>(0) + 54)</h3>
<p>restore preferences from disk</p> <h3>#define BRLAPI_KEY_CMD_PREFMENU (<b>BRLAPI_KEY_CMD</b>(0) + 52)</h3>
<p>enter/leave preferences menu</p> <h3>#define BRLAPI_KEY_CMD_PREFRESET (<b>BRLAPI_KEY_CMD</b>(0) + 155)</h3>
<p>reset preferences to defaults</p> <h3>#define BRLAPI_KEY_CMD_PREFSAVE (<b>BRLAPI_KEY_CMD</b>(0) + 53)</h3>
<p>save preferences to disk</p> <h3>#define BRLAPI_KEY_CMD_PRINDENT <b>BRLAPI_KEY_CMD</b>(7)</h3>
<p>go up to nearest line with less indent than character</p> <h3>#define BRLAPI_KEY_CMD_PRNBWIN (<b>BRLAPI_KEY_CMD</b>(0) + 122)</h3>
<p>go backward to nearest non-blank braille window</p> <h3>#define BRLAPI_KEY_CMD_PRPGRPH (<b>BRLAPI_KEY_CMD</b>(0) + 13)</h3>
<p>go up to first line of paragraph</p> <h3>#define BRLAPI_KEY_CMD_PRPROMPT (<b>BRLAPI_KEY_CMD</b>(0) + 15)</h3>
<p>go up to previous command prompt</p> <h3>#define BRLAPI_KEY_CMD_PRSEARCH (<b>BRLAPI_KEY_CMD</b>(0) + 17)</h3>
<p>search backward for clipboard text</p> <h3>#define BRLAPI_KEY_CMD_REFRESH (<b>BRLAPI_KEY_CMD</b>(0) + 127)</h3>
<p>refresh braille display</p> <h3>#define BRLAPI_KEY_CMD_REFRESH_LINE <b>BRLAPI_KEY_CMD</b>(25)</h3>
<p>refresh braille line</p> <h3>#define BRLAPI_KEY_CMD_RESTARTBRL (<b>BRLAPI_KEY_CMD</b>(0) + 74)</h3>
<p>restart braille driver</p> <h3>#define BRLAPI_KEY_CMD_RESTARTSPEECH (<b>BRLAPI_KEY_CMD</b>(0) + 75)</h3>
<p>restart speech driver</p> <h3>#define BRLAPI_KEY_CMD_RETURN (<b>BRLAPI_KEY_CMD</b>(0) + 31)</h3>
<p>go to screen cursor or go back after cursor tracking</p> <h3>#define BRLAPI_KEY_CMD_ROUTE <b>BRLAPI_KEY_CMD</b>(1)</h3>
<p>bring screen cursor to character</p> <h3>#define BRLAPI_KEY_CMD_ROUTE_CURR_LOCN (<b>BRLAPI_KEY_CMD</b>(0) + 104)</h3>
<p>bring screen cursor to speech cursor</p> <h3>#define BRLAPI_KEY_CMD_ROUTE_LINE <b>BRLAPI_KEY_CMD</b>(24)</h3>
<p>bring screen cursor to line</p> <h3>#define BRLAPI_KEY_CMD_ROUTE_SPEECH <b>BRLAPI_KEY_CMD</b>(28)</h3>
<p>bring speech cursor to character</p> <h3>#define BRLAPI_KEY_CMD_SAY_ABOVE (<b>BRLAPI_KEY_CMD</b>(0) + 64)</h3>
<p>speak from top of screen through current line</p> <h3>#define BRLAPI_KEY_CMD_SAY_ALL (<b>BRLAPI_KEY_CMD</b>(0) + 152)</h3>
<p>speak from top of screen through bottom of screen</p> <h3>#define BRLAPI_KEY_CMD_SAY_BELOW (<b>BRLAPI_KEY_CMD</b>(0) + 65)</h3>
<p>speak from current line through bottom of screen</p> <h3>#define BRLAPI_KEY_CMD_SAY_FASTER (<b>BRLAPI_KEY_CMD</b>(0) + 67)</h3>
<p>increase speaking rate</p> <h3>#define BRLAPI_KEY_CMD_SAY_HIGHER (<b>BRLAPI_KEY_CMD</b>(0) + 151)</h3>
<p>increase speaking pitch</p> <h3>#define BRLAPI_KEY_CMD_SAY_LINE (<b>BRLAPI_KEY_CMD</b>(0) + 63)</h3>
<p>speak current line</p> <h3>#define BRLAPI_KEY_CMD_SAY_LOUDER (<b>BRLAPI_KEY_CMD</b>(0) + 69)</h3>
<p>increase speaking volume</p> <h3>#define BRLAPI_KEY_CMD_SAY_LOWER (<b>BRLAPI_KEY_CMD</b>(0) + 150)</h3>
<p>decrease speaking pitch</p> <h3>#define BRLAPI_KEY_CMD_SAY_SLOWER (<b>BRLAPI_KEY_CMD</b>(0) + 66)</h3>
<p>decrease speaking rate</p> <h3>#define BRLAPI_KEY_CMD_SAY_SOFTER (<b>BRLAPI_KEY_CMD</b>(0) + 68)</h3>
<p>decrease speaking volume</p> <h3>#define BRLAPI_KEY_CMD_SCR_START (<b>BRLAPI_KEY_CMD</b>(0) + 119)</h3>
<p>start the screen driver</p> <h3>#define BRLAPI_KEY_CMD_SCR_STOP (<b>BRLAPI_KEY_CMD</b>(0) + 118)</h3>
<p>stop the screen driver</p> <h3>#define BRLAPI_KEY_CMD_SELECTVT <b>BRLAPI_KEY_CMD</b>(30)</h3>
<p>bind to specific virtual terminal</p> <h3>#define BRLAPI_KEY_CMD_SELECTVT_NEXT (<b>BRLAPI_KEY_CMD</b>(0) + 121)</h3>
<p>bind to the next virtual terminal</p> <h3>#define BRLAPI_KEY_CMD_SELECTVT_PREV (<b>BRLAPI_KEY_CMD</b>(0) + 120)</h3>
<p>bind to the previous virtual terminal</p> <h3>#define BRLAPI_KEY_CMD_SET_ATTRIBUTES_TABLE <b>BRLAPI_KEY_CMD</b>(20)</h3>
<p>set attributes table</p> <h3>#define BRLAPI_KEY_CMD_SET_CONTRACTION_TABLE <b>BRLAPI_KEY_CMD</b>(21)</h3>
<p>set contraction table</p> <h3>#define BRLAPI_KEY_CMD_SET_KEYBOARD_TABLE <b>BRLAPI_KEY_CMD</b>(22)</h3>
<p>set keyboard table</p> <h3>#define BRLAPI_KEY_CMD_SET_LANGUAGE_PROFILE <b>BRLAPI_KEY_CMD</b>(23)</h3>
<p>set language profile</p> <h3>#define BRLAPI_KEY_CMD_SET_TEXT_TABLE <b>BRLAPI_KEY_CMD</b>(19)</h3>
<p>set text table</p> <h3>#define BRLAPI_KEY_CMD_SETLEFT <b>BRLAPI_KEY_CMD</b>(10)</h3>
<p>place left end of braille window at character</p> <h3>#define BRLAPI_KEY_CMD_SETMARK <b>BRLAPI_KEY_CMD</b>(11)</h3>
<p>remember current braille window position</p> <h3>#define BRLAPI_KEY_CMD_SHIFT (<b>BRLAPI_KEY_CMD</b>(0) + 77)</h3>
<p>cycle the Shift sticky input modifier (next, on, off)</p> <h3>#define BRLAPI_KEY_CMD_SHOW_CURR_LOCN (<b>BRLAPI_KEY_CMD</b>(0) + 106)</h3>
<p>set speech cursor visibility on/off</p> <h3>#define BRLAPI_KEY_CMD_SIXDOTS (<b>BRLAPI_KEY_CMD</b>(0) + 34)</h3>
<p>set text style 6-dot/8-dot</p> <h3>#define BRLAPI_KEY_CMD_SKPBLNKWINS (<b>BRLAPI_KEY_CMD</b>(0) + 37)</h3>
<p>set skipping of blank braille windows on/off</p> <h3>#define BRLAPI_KEY_CMD_SKPIDLNS (<b>BRLAPI_KEY_CMD</b>(0) + 36)</h3>
<p>set skipping of lines with identical content on/off</p> <h3>#define BRLAPI_KEY_CMD_SLIDEWIN (<b>BRLAPI_KEY_CMD</b>(0) + 35)</h3>
<p>set sliding braille window on/off</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_CURR_CHAR (<b>BRLAPI_KEY_CMD</b>(0) + 89)</h3>
<p>speak current character</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_CURR_LINE (<b>BRLAPI_KEY_CMD</b>(0) + 95)</h3>
<p>speak current line</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_CURR_LOCN (<b>BRLAPI_KEY_CMD</b>(0) + 105)</h3>
<p>speak speech cursor location</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_CURR_PWRD (<b>BRLAPI_KEY_CMD</b>(0) + 159)</h3>
<p>speak current partial (identifier or symbols) word</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_CURR_WORD (<b>BRLAPI_KEY_CMD</b>(0) + 92)</h3>
<p>speak current whitespace-delimited word</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_FRST_CHAR (<b>BRLAPI_KEY_CMD</b>(0) + 98)</h3>
<p>go to and speak first non-blank character on line</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_FRST_LINE (<b>BRLAPI_KEY_CMD</b>(0) + 100)</h3>
<p>go to and speak first non-blank line on screen</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_INDENT (<b>BRLAPI_KEY_CMD</b>(0) + 125)</h3>
<p>speak indent of current line</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_LAST_CHAR (<b>BRLAPI_KEY_CMD</b>(0) + 99)</h3>
<p>go to and speak last non-blank character on line</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_LAST_LINE (<b>BRLAPI_KEY_CMD</b>(0) + 101)</h3>
<p>go to and speak last non-blank line on screen</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_NEXT_CHAR (<b>BRLAPI_KEY_CMD</b>(0) + 91)</h3>
<p>go to and speak next character</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_NEXT_LINE (<b>BRLAPI_KEY_CMD</b>(0) + 97)</h3>
<p>go to and speak next line</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_NEXT_PWRD (<b>BRLAPI_KEY_CMD</b>(0) + 161)</h3>
<p>go to and speak next partial (identifier or symbols) word</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_NEXT_WORD (<b>BRLAPI_KEY_CMD</b>(0) + 94)</h3>
<p>go to and speak next whitespace-delimited word</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_PREV_CHAR (<b>BRLAPI_KEY_CMD</b>(0) + 90)</h3>
<p>go to and speak previous character</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_PREV_LINE (<b>BRLAPI_KEY_CMD</b>(0) + 96)</h3>
<p>go to and speak previous line</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_PREV_PWRD (<b>BRLAPI_KEY_CMD</b>(0) + 160)</h3>
<p>go to and speak previous partial (identifier or symbols) word</p> <h3>#define BRLAPI_KEY_CMD_SPEAK_PREV_WORD (<b>BRLAPI_KEY_CMD</b>(0) + 93)</h3>
<p>go to and speak previous whitespace-delimited word</p> <h3>#define BRLAPI_KEY_CMD_SPELL_CURR_LINE (<b>BRLAPI_KEY_CMD</b>(0) + 163)</h3>
<p>spell current line</p> <h3>#define BRLAPI_KEY_CMD_SPELL_CURR_PWRD (<b>BRLAPI_KEY_CMD</b>(0) + 162)</h3>
<p>spell current partial (identifier or symbols) word</p> <h3>#define BRLAPI_KEY_CMD_SPELL_CURR_WORD (<b>BRLAPI_KEY_CMD</b>(0) + 103)</h3>
<p>spell current whitespace-delimited word</p> <h3>#define BRLAPI_KEY_CMD_SPK_PUNCT_LEVEL (<b>BRLAPI_KEY_CMD</b>(0) + 157)</h3>
<p>cycle speech punctuation level</p> <h3>#define BRLAPI_KEY_CMD_SPK_START (<b>BRLAPI_KEY_CMD</b>(0) + 117)</h3>
<p>start the speech driver</p> <h3>#define BRLAPI_KEY_CMD_SPK_STOP (<b>BRLAPI_KEY_CMD</b>(0) + 116)</h3>
<p>stop the speech driver</p> <h3>#define BRLAPI_KEY_CMD_SPKHOME (<b>BRLAPI_KEY_CMD</b>(0) + 62)</h3>
<p>go to current speaking position</p> <h3>#define BRLAPI_KEY_CMD_SWITCHVT <b>BRLAPI_KEY_CMD</b>(6)</h3>
<p>switch to specific virtual terminal</p> <h3>#define BRLAPI_KEY_CMD_SWITCHVT_NEXT (<b>BRLAPI_KEY_CMD</b>(0) + 71)</h3>
<p>switch to the next virtual terminal</p> <h3>#define BRLAPI_KEY_CMD_SWITCHVT_PREV (<b>BRLAPI_KEY_CMD</b>(0) + 70)</h3>
<p>switch to the previous virtual terminal</p> <h3>#define BRLAPI_KEY_CMD_TIME (<b>BRLAPI_KEY_CMD</b>(0) + 81)</h3>
<p>show current date and time</p> <h3>#define BRLAPI_KEY_CMD_TOP (<b>BRLAPI_KEY_CMD</b>(0) + 9)</h3>
<p>go to top line</p> <h3>#define BRLAPI_KEY_CMD_TOP_LEFT (<b>BRLAPI_KEY_CMD</b>(0) + 11)</h3>
<p>go to beginning of top line</p> <h3>#define BRLAPI_KEY_CMD_TOUCH_AT <b>BRLAPI_KEY_CMD</b>(39)</h3>
<p>current reading location</p> <h3>#define BRLAPI_KEY_CMD_TOUCH_NAV (<b>BRLAPI_KEY_CMD</b>(0) + 124)</h3>
<p>set touch navigation on/off</p> <h3>#define BRLAPI_KEY_CMD_TUNES (<b>BRLAPI_KEY_CMD</b>(0) + 46)</h3>
<p>set alert tunes on/off</p> <h3>#define BRLAPI_KEY_CMD_TXTSEL_ALL (<b>BRLAPI_KEY_CMD</b>(0) + 130)</h3>
<p>select all of the text</p> <h3>#define BRLAPI_KEY_CMD_TXTSEL_CLEAR (<b>BRLAPI_KEY_CMD</b>(0) + 129)</h3>
<p>clear the text selection</p> <h3>#define BRLAPI_KEY_CMD_TXTSEL_SET <b>BRLAPI_KEY_CMD</b>(27)</h3>
<p>set text selection</p> <h3>#define BRLAPI_KEY_CMD_TXTSEL_START <b>BRLAPI_KEY_CMD</b>(26)</h3>
<p>start text selection</p> <h3>#define BRLAPI_KEY_CMD_UNSTICK (<b>BRLAPI_KEY_CMD</b>(0) + 111)</h3>
<p>clear all sticky input modifiers</p> <h3>#define BRLAPI_KEY_CMD_UPPER (<b>BRLAPI_KEY_CMD</b>(0) + 78)</h3>
<p>cycle the Upper sticky input modifier (next, on, off)</p> <h3>#define BRLAPI_KEY_CMD_WINDN (<b>BRLAPI_KEY_CMD</b>(0) + 4)</h3>
<p>go down several lines</p> <h3>#define BRLAPI_KEY_CMD_WINUP (<b>BRLAPI_KEY_CMD</b>(0) + 3)</h3>
<p>go up several lines</p> <h3>#define BRLAPI_KEY_CODE_MASK UINT64_C(0X000000001FFFFFFF)</h3>
<p>Mask for code of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_KEY_CODE_SHIFT 0</h3>
<p>Shift for code of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_KEY_FLAGS_MASK UINT64_C(0XFFFFFFFF00000000)</h3>
<p>Mask for flags of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_KEY_FLAGS_SHIFT 32</h3>
<p>Shift for flags of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_KEY_FLG( v)</h3>
<p><b>Value:</b></p>
<pre>((brlapi_keyCode_t)(v) &lt;&lt; BRLAPI_KEY_FLAGS_SHIFT)</pre>

 <h3>#define BRLAPI_KEY_FLG_ALTGR <b>BRLAPI_KEY_FLG</b>(0X10)</h3>
<p>altgr (right alt) key pressed</p> <h3>#define BRLAPI_KEY_FLG_CAPSLOCK <b>BRLAPI_KEY_FLG</b>(0X80)</h3>
<p>capslock key pressed</p> <h3>#define BRLAPI_KEY_FLG_CONTROL <b>BRLAPI_KEY_FLG</b>(0X04)</h3>
<p>control key pressed</p> <h3>#define BRLAPI_KEY_FLG_ESCAPED <b>BRLAPI_KEY_FLG</b>(0X40)</h3>
<p>prefix with escape</p> <h3>#define BRLAPI_KEY_FLG_GUI <b>BRLAPI_KEY_FLG</b>(0X20)</h3>
<p>gui (windows) key pressed</p> <h3>#define BRLAPI_KEY_FLG_KBD_EMUL0 <b>BRLAPI_KEY_FLG</b>(0X0200)</h3>
<p>it is an emulation 0 scan code</p> <h3>#define BRLAPI_KEY_FLG_KBD_EMUL1 <b>BRLAPI_KEY_FLG</b>(0X0400)</h3>
<p>it is an emulation 1 scan code</p> <h3>#define BRLAPI_KEY_FLG_KBD_RELEASE <b>BRLAPI_KEY_FLG</b>(0X0100)</h3>
<p>it is a release scan code</p> <h3>#define BRLAPI_KEY_FLG_META <b>BRLAPI_KEY_FLG</b>(0X08)</h3>
<p>meta (left alt) key pressed</p> <h3>#define BRLAPI_KEY_FLG_MOD1 <b>BRLAPI_KEY_FLG</b>(0x00000008)</h3>
<p>Standard X modifiers Mod1 modifier (AKA meta)</p> <h3>#define BRLAPI_KEY_FLG_MOD2 <b>BRLAPI_KEY_FLG</b>(0x00000010)</h3>
<p>Mod2 modifier (usually numlock)</p> <h3>#define BRLAPI_KEY_FLG_MOD3 <b>BRLAPI_KEY_FLG</b>(0x00000020)</h3>
<p>Mod3 modifier</p> <h3>#define BRLAPI_KEY_FLG_MOD4 <b>BRLAPI_KEY_FLG</b>(0x00000040)</h3>
<p>Mod4 modifier</p> <h3>#define BRLAPI_KEY_FLG_MOD5 <b>BRLAPI_KEY_FLG</b>(0x00000080)</h3>
<p>Mod5 modifier (usually Alt-Gr)</p> <h3>#define BRLAPI_KEY_FLG_MOTION_ROUTE <b>BRLAPI_KEY_FLG</b>(0X0400)</h3>
<p>bring screen cursor into braille window after function</p> <h3>#define BRLAPI_KEY_FLG_MOTION_SCALED <b>BRLAPI_KEY_FLG</b>(0X0800)</h3>
<p>scale arg=0X00-0XFF to screen height</p> <h3>#define BRLAPI_KEY_FLG_MOTION_TOLEFT <b>BRLAPI_KEY_FLG</b>(0X1000)</h3>
<p>go to beginning of line</p> <h3>#define BRLAPI_KEY_FLG_SHIFT <b>BRLAPI_KEY_FLG</b>(0X01)</h3>
<p>shift key pressed</p> <h3>#define BRLAPI_KEY_FLG_TOGGLE_MASK (<b>BRLAPI_KEY_FLG_TOGGLE_ON</b> | <b>BRLAPI_KEY_FLG_TOGGLE_OFF</b>)</h3>
<p>mask for all toggle flags</p> <h3>#define BRLAPI_KEY_FLG_TOGGLE_OFF <b>BRLAPI_KEY_FLG</b>(0X0200)</h3>
<p>disable feature</p> <h3>#define BRLAPI_KEY_FLG_TOGGLE_ON <b>BRLAPI_KEY_FLG</b>(0X0100)</h3>
<p>enable feature</p> <h3>#define BRLAPI_KEY_FLG_UPPER <b>BRLAPI_KEY_FLG</b>(0X02)</h3>
<p>convert to uppercase</p> <h3>#define BRLAPI_KEY_MAX UINT64_C(0XFFFFFFFFFFFFFFFF)</h3>
<p>Brlapi_keyCode_t's biggest value</p>

<p>As defined in &lt;stdint.h&gt;</p> <h3>#define BRLAPI_KEY_SYM_BACKSPACE UINT64_C(0X0000FF08)</h3>
<p>Standard X keysyms</p> <h3>#define BRLAPI_KEY_SYM_DELETE UINT64_C(0X0000FFFF)</h3> <h3>#define BRLAPI_KEY_SYM_DOWN UINT64_C(0X0000FF54)</h3> <h3>#define BRLAPI_KEY_SYM_END UINT64_C(0X0000FF57)</h3> <h3>#define BRLAPI_KEY_SYM_ESCAPE UINT64_C(0X0000FF1B)</h3> <h3>#define BRLAPI_KEY_SYM_FUNCTION UINT64_C(0X0000FFBE)</h3> <h3>#define BRLAPI_KEY_SYM_HOME UINT64_C(0X0000FF50)</h3> <h3>#define BRLAPI_KEY_SYM_INSERT UINT64_C(0X0000FF63)</h3> <h3>#define BRLAPI_KEY_SYM_LEFT UINT64_C(0X0000FF51)</h3> <h3>#define BRLAPI_KEY_SYM_LINEFEED UINT64_C(0X0000FF0D)</h3> <h3>#define BRLAPI_KEY_SYM_PAGE_DOWN UINT64_C(0X0000FF56)</h3> <h3>#define BRLAPI_KEY_SYM_PAGE_UP UINT64_C(0X0000FF55)</h3> <h3>#define BRLAPI_KEY_SYM_RIGHT UINT64_C(0X0000FF53)</h3> <h3>#define BRLAPI_KEY_SYM_TAB UINT64_C(0X0000FF09)</h3> <h3>#define BRLAPI_KEY_SYM_UNICODE UINT64_C(0X01000000)</h3> <h3>#define BRLAPI_KEY_SYM_UP UINT64_C(0X0000FF52)</h3> <h3>#define BRLAPI_KEY_TYPE_CMD UINT64_C(0X0000000020000000)</h3>
<p>Braille command <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_KEY_TYPE_MASK UINT64_C(0X00000000E0000000)</h3>
<p>Mask for type of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_KEY_TYPE_SHIFT 29</h3>
<p>Shift for type of <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_KEY_TYPE_SYM UINT64_C(0X0000000000000000)</h3>
<p>X Keysym <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_KEYCODE_C( value)</h3>
<p><b>Value:</b></p>
<pre>UINT64_C(value)</pre>

<p>Define a <b>brlapi_keyCode_t</b> constant</p> <h3>#define BRLAPI_PRIuKEYCODE PRIu64</h3>
<p>Unsigned decimal print format for <b>brlapi_keyCode_t</b></p> <h3>#define BRLAPI_PRIxKEYCODE PRIx64</h3>
<p>Hexadecimal print format for <b>brlapi_keyCode_t</b></p> <h2>Typedef Documentation</h2> <h3>typedef uint64_t <b>brlapi_keyCode_t</b></h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>

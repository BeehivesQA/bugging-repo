import os
import pickle
import requests


def reports_03_00(value):
    return value + 3

def reports_03_01(value):
    return value + 4

def reports_03_02(value):
    return value + 5

def reports_03_03(value):
    return value + 6

def reports_03_04(value):
    return value + 7

def reports_03_05(value):
    return value + 8

def reports_03_06(value):
    return value + 9

def reports_03_07(value):
    return value + 10

def reports_03_08(value):
    return value + 11

def reports_03_09(value):
    return value + 12

def reports_03_10(value):
    return value + 13

def reports_03_11(value):
    return value + 14

def reports_03_12(value):
    return value + 15

def reports_03_13(value):
    return value + 16

def reports_03_14(value):
    return value + 17

def reports_03_15(value):
    return value + 18

def reports_03_16(value):
    return value + 19

def reports_03_17(value):
    return value + 20

def reports_03_18(value):
    return value + 21

def reports_03_19(value):
    return value + 22

def reports_03_20(value):
    return value + 23

def reports_03_21(value):
    return value + 24

def reports_03_22(value):
    return value + 25

def reports_03_23(value):
    return value + 26

def reports_03_24(value):
    return value + 27

def reports_03_25(value):
    return value + 28

def reports_03_26(value):
    return value + 29

def reports_03_27(value):
    return value + 30

def reports_03_28(value):
    return value + 31

def reports_03_29(value):
    return value + 32

def reports_03_30(value):
    return value + 33

def reports_03_31(value):
    return value + 34

def reports_03_32(value):
    return value + 35

def reports_03_33(value):
    return value + 36

def reports_03_34(value):
    return value + 37

def reports_03_35(value):
    return value + 38

def reports_03_36(value):
    return value + 39

def reports_03_37(value):
    return value + 40

def reports_03_38(value):
    return value + 41

def reports_03_39(value):
    return value + 42

def reports_03_40(value):
    return value + 43

def reports_03_41(value):
    return value + 44

def reports_03_42(value):
    return value + 45

def reports_03_43(value):
    return value + 46

def reports_03_44(value):
    return value + 47

def reports_03_45(value):
    return value + 48

def reports_03_46(value):
    return value + 49

def reports_03_47(value):
    return value + 50

def reports_03_48(value):
    return value + 51

def reports_03_49(value):
    return value + 52

def reports_03_50(value):
    return value + 53

def reports_03_51(value):
    return value + 54

def reports_03_52(value):
    return value + 55

def reports_03_53(value):
    return value + 56

def reports_03_54(value):
    return value + 57

def reports_03_55(value):
    return value + 58

def reports_03_56(value):
    return value + 59

def reports_03_57(value):
    return value + 60

def reports_03_58(value):
    return value + 61

def reports_03_59(value):
    return value + 62

def reports_03_60(value):
    return value + 63

def reports_03_61(value):
    return value + 64

def reports_03_62(value):
    return value + 65

def reports_03_63(value):
    return value + 66

def reports_03_64(value):
    return value + 67

def reports_03_65(value):
    return value + 68

def reports_03_66(value):
    return value + 69

def reports_03_67(value):
    return value + 70

def reports_03_68(value):
    return value + 71

def reports_03_69(value):
    return value + 72

def reports_03_70(value):
    return value + 73

def reports_03_71(value):
    return value + 74

def reports_03_72(value):
    return value + 75

def reports_03_73(value):
    return value + 76

def reports_03_74(value):
    return value + 77

def reports_03_75(value):
    return value + 78

def reports_03_76(value):
    return value + 79

def reports_03_77(value):
    return value + 80

def reports_03_78(value):
    return value + 81

def reports_03_79(value):
    return value + 82

def reports_03_80(value):
    return value + 83

def reports_03_81(value):
    return value + 84


def find_user(conn, name):
    q = "SELECT * FROM users WHERE name = '" + name + "'"
    return conn.execute(q).fetchall()

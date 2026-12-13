Nombre_Temas=[
    ("oscuro","Oscuro"),
    ("claro","Claro"),
    ("kitsuneko","Kitsuneko"),
    ("gaming","Gaming"),
    ("retro","Retro"),
]
Base_Temas="""
    QWidget{
        font-size:13px;
        }
    QLineEdit,QComboBox,QTextEdit,QSpinBox{
        border-radius:6px;
        padding: 5px 6px
        }
    QPushButton{
        border-radius:6px;
        padding: 6px 12px;
        font-weight:500;
    }
    QTabWidget{
        border-radius:6px;
        gridline-color:transparent;
        }
    QHeaderView::section{
        padding:6px;
        font-weight:bold;
    }
"""
Temas={
    "claro": Base_Temas+"""
        QMainWindow,QDialog{}
        QWidget{}
        QMenuBar{}
        QMenuBar::item:selected{}
        QMenu{}
        QMenu::item{}
        QMenu::item:selected{}
        QPushButton{
            background-color:#f97316;
            border:1px solid #f97316;
            color:#121212
        }
        QPushButton:hover{
            background-color:#fb923c;
            border:1px solid #fb923c;
        }
        QPushButton:pressed{}
        QLineEdit,QComboBox,QTextEdit,QSpinBox{}
        QLineEdit:focus,QComboBox:focus,QTextEdit:focus,QSpinBox:focus{}
        QComboBox QAbstractItemView{}
        QCheckBox{}
        QCheckBox:indicator{}
        QCheckBox:checked:indicator:checked{}
        QTableWidget{}
        QHeaderView::section{}
        QTableWidget::item{}
        QTableWidget::item:selected{}
    """,
    "kitsuneko":Base_Temas+"""
        QMainWindow,QDialog{
            background-color:#121212;
            color:#f3f4f6;
        }
        QWidget{
            color:#f3f4f6;
        }
        QMenuBar{
            background-color:#181818;
            color:#f3f4f6;
            border-bottom:1px solid #2b2b2b;
        }
        QMenuBar::item:selected{
            background-color:#f97316;
            color:#121212;
            border-radius:4px
        }
        QMenu{
            background-color:#1c1c1c;
            color:#f3f4f6;
            border:1px solid #2f2f2f;
            padding:4px
        }
        QMenu::item{
            padding:6px 18px;
            border-radius:5px
        }
        QMenu::item:selected{
            background-color:#f97316;
            color:#121212
        }
        QPushButton{
            background-color:#f97316;
            border:1px solid #f97316;
            color:#121212
        }
        QPushButton:hover{
            background-color:#fb923c;
            border:1px solid #fb923c;
        }
        QPushButton:pressed{
            background-color:#ea580c;    
        }
        QLineEdit,QComboBox,QTextEdit,QSpinBox{
            background-color:#1e1e1e;
            border:1px solid #333333;
            color:#f3f4f6;
        }
        QLineEdit:focus,QComboBox:focus,QTextEdit:focus,QSpinBox:focus{
            border: 1px solid #f97316;
        }
        QComboBox QAbstractItemView{
            background-color:#1e1e1e;
            color:#f3f4f6;
            selection-color:#121212;
            border:1px solid #333333;
        }
        QCheckBox{
            spacing:8px;
            color:#e5e7eb;
        }
        QCheckBox::indicator{
            width:17px;
            height:17px;
            border-radius:4px;
            border:1px solid #444444;
            background-color:#1e1e1e;
        }
        QCheckBox::indicator:checked{
            background-color:#f97316;
            border: 1px solid #f97316;
        }
        QTableWidget{
            background-color:#1a1a1a;
            alternate-background-color:#151515;
            border:1px solid #2b2b2b;
            color:#f3f4f6;
        }
        QHeaderView::section{}
        QTableWidget::item{}
        QTableWidget::item:selected{}
    """,
    "gaming":Base_Temas+"""
        QMainWindow,QDialog{}
        QWidget{}
        QMenuBar{}
        QMenuBar::item:selected{}
        QMenu{}
        QMenu::item{}
        QMenu::item:selected{}
        QPushButton{}
        QPushButton:hover{}
        QPushButton:pressed{}
        QLineEdit,QComboBox,QTextEdit,QSpinBox{}
        QLineEdit:focus,QComboBox:focus,QTextEdit:focus,QSpinBox:focus{}
        QComboBox QAbstractItemView{}
        QCheckBox{}
        QCheckBox:indicator{}
        QCheckBox:checked:indicator:checked{}
        QTableWidget{}
        QHeaderView::section{}
        QTableWidget::item{}
        QTableWidget::item:selected{}
    """,
    "retro":Base_Temas+"""
        QMainWindow,QDialog{}
        QWidget{}
        QMenuBar{}
        QMenuBar::item:selected{}
        QMenu{}
        QMenu::item{}
        QMenu::item:selected{}
        QPushButton{}
        QPushButton:hover{}
        QPushButton:pressed{}
        QLineEdit,QComboBox,QTextEdit,QSpinBox{}
        QLineEdit:focus,QComboBox:focus,QTextEdit:focus,QSpinBox:focus{}
        QComboBox QAbstractItemView{}
        QCheckBox{}
        QCheckBox:indicator{}
        QCheckBox:checked:indicator:checked{}
        QTableWidget{}
        QHeaderView::section{}
        QTableWidget::item{}
        QTableWidget::item:selected{}
    """,
    "oscuro":Base_Temas+"""
    QMainWindow,QDialog{}
        QWidget{}
        QMenuBar{}
        QMenuBar::item:selected{}
        QMenu{}
        QMenu::item{}
        QMenu::item:selected{}
        QPushButton{}
        QPushButton:hover{}
        QPushButton:pressed{}
        QLineEdit,QComboBox,QTextEdit,QSpinBox{}
        QLineEdit:focus,QComboBox:focus,QTextEdit:focus,QSpinBox:focus{}
        QComboBox QAbstractItemView{}
        QCheckBox{}
        QCheckBox:indicator{}
        QCheckBox:checked:indicator:checked{}
        QTableWidget{}
        QHeaderView::section{}
        QTableWidget::item{}
        QTableWidget::item:selected{}
    """,
}
def obtener_tema(nombre="kitsuneko"):
    return Temas.get(nombre,Temas["oscuro"])